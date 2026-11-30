# https://www.cs.toronto.edu/~david/course-notes/csc110-111/16-abstract-syntax-trees/01-abstract-syntax-trees.html
# https://docs.python.org/3/library/ast.html
# https://www.geeksforgeeks.org/python/difference-between-eval-and-ast-literal-eval-in-python/

import ast

from runtime import RuntimeState


def evaluate_expression(expression: str, runtime_state: RuntimeState):
    """The purpose of this function is to return an evaluated expression such as 'x + 2', where x is some value.
    important for wanting to print a value like 'x+5' or can also be used for decisions such as 'if x+1<10'.

    [ ! ] Should not be used for assigning variables, in examples like 'x = x+1', use 'execute_assignment' for that


    Args:
        expression (str): the expression to be evaluated
        runtime_state (RuntimeState): runtime state, its own class

    Returns:
        Value
    """
    parsed_expression = ast.parse(
        expression.strip(), mode="eval"
    )  # evaluates a string expression and builds the AST. We then evaluate the body of that
    return _evaluate_node(parsed_expression.body, runtime_state)


def execute_assignment(expression: str, runtime_state: RuntimeState):
    """This function is meant to evaluate and assign a variable, for example, 'x=x+1'

    Args:
        expression (str): _description_
        runtime_state (RuntimeState): runtime state, its own class
    """
    statements = ast.parse(expression.strip()).body
    match statements:
        case [ast.Assign(targets=[ast.Name(id=variable_name)], value=right_expression)]:
            value = _evaluate_node(right_expression, runtime_state)
            runtime_state.set_variable(variable_name, value)
        case _:
            raise ValueError(
                "expected assingment expression such as x= 5, x=y+1, or x=x+1"
            )


def _evaluate_node(expression_node, runtime_state: RuntimeState):
    """
    Later more operations can we added such as mod, floordiv, powers, 
    """
    match expression_node:
        # ------ Special Cases ------
        # if a constant is evaluated, return the value  (an int, float, or bool)
        case ast.Constant(value=value) if type(value) in (int, float, bool):
            return value
        # in the case where a variable is getting evaluated, get it from the runtime
        case ast.Name(id=variable_name):
            return runtime_state.get_variable(variable_name)

        case ast.UnaryOp(
            op=ast.USub(), operand=operand_expression
        ):  # to handle leading negatives such as '-x'
            return -_evaluate_node(operand_expression, runtime_state)

        # ------ Arithmic Operations ------

        # call the evaluate recursively to evaluate the left side
        # call the evaluate recursively to evaluate the right side and do ___ operation on them together

        case ast.BinOp(left=left_expression, op=ast.Add(), right=right_expression):
            return _evaluate_node(left_expression, runtime_state) + _evaluate_node(
                right_expression, runtime_state
            )

        case ast.BinOp(left=left_expression, op=ast.Sub(), right=right_expression):
            return _evaluate_node(left_expression, runtime_state) - _evaluate_node(
                right_expression, runtime_state
            )

        case ast.BinOp(left=left_expression, op=ast.Mult(), right=right_expression):
            return _evaluate_node(left_expression, runtime_state) * _evaluate_node(
                right_expression, runtime_state
            )
        case ast.BinOp(left=left_expression, op=ast.Div(), right=right_expression):
            return _evaluate_node(left_expression, runtime_state) / _evaluate_node(
                right_expression, runtime_state
            )
            
            
        
        case _:
            raise ValueError("Unsupported expression")
