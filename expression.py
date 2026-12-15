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

        # ------ Boolean Operations and Comparisons ------

        case ast.Compare(
            left=left_expression,
            ops=comparison_operators,
            comparators=right_expressions,
        ):
            left_value = _evaluate_node(
                left_expression, runtime_state
            )  # evaluate the very left side first, (recursion)

            """"
            The reason this for loop is used, is to handle chaining comparisons like '1 < x < 10 < y < 100', 
            ast requires the ops and comparators to be lists anyways so this addition is a nice QOL and doesn't affect the code much.
            it was a fairly easy change.
            
            It will first set a left and right, do the comparison, then it will set the new left to the current right, and the new right to the next comparator in the list
            """
            for (
                comparison_operator,
                right_expression,
            ) in zip(  # zip requirzed to fix bug, solution on stack overflow, https://stackoverflow.com/questions/52083823/unpacking-multiple-arguments-from-a-list-in-a-for-loop
                comparison_operators,
                right_expressions,
            ):
                right_value = _evaluate_node(
                    right_expression, runtime_state
                )  # evaluate the current right side

                match (
                    comparison_operator
                ):  # match the operator to the right one, and do the proper comparison
                    case ast.Eq():
                        comparison = left_value == right_value
                    case ast.NotEq():
                        comparison = left_value != right_value
                    case ast.Lt():
                        comparison = left_value < right_value
                    case ast.LtE():
                        comparison = left_value <= right_value
                    case ast.Gt():
                        comparison = left_value > right_value
                    case ast.GtE():
                        comparison = left_value >= right_value
                    case _:
                        raise ValueError("Unsupported comparison")
                if (
                    not comparison
                ):  # if one of the cases ends up as false, whole thing is false
                    return False
                left_value = right_value  # change the current left value to be the current right, for the next iteration
            return True  # if all pass return True

        case ast.BoolOp(op=ast.And(), values=operand_expressions):
            # all() check if everything is True
            return all(
                _evaluate_node(operand_expression, runtime_state)
                for operand_expression in operand_expressions
            )

        case ast.BoolOp(op=ast.Or(), values=operand_expressions):
            # any() checks if any are true
            return any(
                _evaluate_node(operand_expression, runtime_state)
                for operand_expression in operand_expressions
            )
            
        case ast.UnaryOp(op=ast.Not(), operand=operand_expression):
            return not _evaluate_node(operand_expression, runtime_state)

        # ------ The Else ------
        case _:
            raise ValueError("Unsupported expression")
