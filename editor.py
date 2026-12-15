from dash import Input, Output, State, ctx, no_update

from gui_utils import flowchart_to_dash_elements
from layout import CONTEXT_MENU
from models import Edge, Node, NodeType


def connect_nodes(flowchart, source, target, branch=None):
    if source not in flowchart.nodes or target not in flowchart.nodes:
        return False

    if flowchart.get_node(source).type == NodeType.END:
        return False

    # a normal edge has branch=None. A decision can have one True and one False edge.
    for edge in flowchart.get_outgoing_edges(source):
        if edge.branch is branch:
            return False

    flowchart.add_edge(Edge(source, target, branch))
    return True


def register_editor_callbacks(app, flowchart):
    @app.callback(
        Output("flowchart", "elements"),
        Output("editor-state", "data"),
        State("editor-state", "data"),
        State("expression", "value"),
        Input("flowchart", "contextMenuData"),
        Input("flowchart", "tapNodeData"),
        Input("save-expression", "n_clicks"),
        Input("cancel-expression", "n_clicks"),
        Input("branch-true", "n_clicks"),
        Input("branch-false", "n_clicks"),
        Input("cancel-branch", "n_clicks"),
        Input("start", "n_clicks"),
        Input("end", "n_clicks"),
        Input("assignment", "n_clicks"),
        Input("decision", "n_clicks"),
        Input("input", "n_clicks"),
        Input("output", "n_clicks"),
        Input("clear", "n_clicks"),
        prevent_initial_call=True, # by default, dash executes a call back when first launched even if the user didn't click anything.
    )
    def update_flowchart(state, expression, menu, clicked, *clicks):
        # *clicks will take the button click counts that aren't used
        button = ctx.triggered_id # ctx.triggered_id contains the id for the button that actually triggered the callback
        state = state or {} # if state is None, for example on first Load, it will make it a dict, preventing an error from using .get()

        # read the actions from previous callbacks
        source = state.get("source")
        target = state.get("target")
        editing_node = state.get("editing_node")

        # make a dict for the next state (which is one of the thing returned by this function)
        next_state = {}
        graph_changed = False # tracks whether the displayed flowchart needs to be updated

        if "flowchart.contextMenuData" in ctx.triggered_prop_ids and menu: # check if the contextmenu triggered the callback
            action = menu["menuItemId"] # get the action in the context menu
            element_id = menu.get("elementId") # get id of element the context menu was used on

            if action == "edit-expression" and element_id in flowchart.nodes: # if edit expression was used on a node
                node = flowchart.get_node(element_id)
                if node.type in (NodeType.START, NodeType.END): # skip start and end nodes since they have no expression
                    return no_update, no_update  # no_update is a special object used by dash to tell the program to not change an output
                next_state["editing_node"] = element_id # change the state dict to contain editing node and the id

            elif action == "connect-node" and element_id in flowchart.nodes: # if the person clicked connect node
                if flowchart.get_node(element_id).type == NodeType.END: # can't connect an end node to anything
                    return no_update, no_update
                next_state["source"] = element_id # set the node they used that on to be source and edit the next state to contain the id

            elif action == "delete-node" and element_id in flowchart.nodes: # if they selected delete node,
                flowchart.remove_node(element_id)
                graph_changed = True

            elif action == "delete-edge" and element_id in flowchart.edges: # if they selected delete edge
                flowchart.remove_edge(element_id)
                graph_changed = True

            elif action == "cancel-connection" and source is not None and target is None:
                next_state = {} # clearing the state will cancel the connection since there will no longer be a source node.

            else:
                return no_update, no_update

        # if a node is left clicked, keep in mind the only time this matters is if linking another node to this
        elif "flowchart.tapNodeData" in ctx.triggered_prop_ids and clicked: # clicked contains info for the node being clicked, that info must not be empty
            if source is None or target is not None: # check that a source exists, and check that a destination doesn't yet exist
                return no_update, no_update

            node_id = clicked["id"]
            if node_id not in flowchart.nodes or source not in flowchart.nodes: # check both nodes are valid
                return no_update, {}

            if flowchart.get_node(source).type == NodeType.DECISION: # if it's a decision branch
                next_state = {"source": source, "target": node_id} # store the edge so that the true or false pop up can come in
            else:
                graph_changed = connect_nodes(flowchart, source, node_id)

        # if the save expression button was clicked and a valid node is being edited
        elif button == "save-expression" and editing_node is not None:
            if editing_node in flowchart.nodes:
                flowchart.get_node(editing_node).expression = expression or "" # set the expression to be what the user typed in, or an empty string
                graph_changed = True

        elif button in ("branch-true", "branch-false") and target is not None: # check if the button the user clicked is in the true or false pop up
            if button == "branch-true":
                branch = True
            else:
                branch = False

            graph_changed = connect_nodes(flowchart, source, target, branch)
        elif button == "clear":
            flowchart.clear()
            graph_changed = True
        elif button in ("cancel-expression", "cancel-branch"):
            # create an empty state to close the pop up
            next_state = {}

        elif button in ("start", "end", "assignment", "decision", "input", "output"):
            flowchart.add_node(Node(NodeType(button)))
            graph_changed = True

        else:
            return no_update, no_update

        # only send new elements to cytoscape if the graph changed
        elements = no_update
        if graph_changed:
            elements = flowchart_to_dash_elements(flowchart)

        return elements, next_state


    # the editor state tells us which pop up or menu option to show
    @app.callback(
        Output("flowchart", "contextMenu"),
        Output("expression-modal", "is_open"),
        Output("expression", "value"),
        Output("branch-modal", "is_open"),
        Input("editor-state", "data"),
    )
    def update_editor(state):
        state = state or {} # set the state to empty dict if it is None, to prevent method error on .get
        source = state.get("source")
        target = state.get("target")
        editing_node = state.get("editing_node")

        menu = CONTEXT_MENU.copy() # copy the original context menu
        if source is not None and target is None:  # if there is a source, and no target (meaning the user is in the middle of linking two nodes)
            menu.append({
                "id": "cancel-connection",
                "label": "Cancel connection",
                "availableOn": ["canvas"], # if the background is clicked, give the option to cancel a connection
            })

        expression_open = False # set the expressions menu to be closed by default
        expression_value = "" # set expression popup to empty string by defaul
        if editing_node in flowchart.nodes: # if the node being edited exists,
            expression_open = True # set the expression menu to open
            expression_value = flowchart.get_node(editing_node).expression # and set the default value to be whatever the node's current expression is, (if any)

        branch_open = target is not None # opens the popup since decision connections are the only ones that store a target
        return menu, expression_open, expression_value, branch_open
