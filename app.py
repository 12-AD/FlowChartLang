import dash_bootstrap_components as dbc
from dash import Dash

from editor import register_editor_callbacks
from execution import register_execution_callbacks
from graph import Flowchart
from interpreter import Interpreter
from layout import create_layout
from models import Edge, Node, NodeType

app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
app.title = "FlowchartLang"

# example graph

flowchart = Flowchart()
start = Node(NodeType.START)
assignment = Node(NodeType.ASSIGNMENT, "x = 5")
output = Node(NodeType.OUTPUT, "x * 2")
end = Node(NodeType.END)
interpreter = Interpreter(flowchart)

for node in [start, assignment, output, end]:
    flowchart.add_node(node)

flowchart.add_edge(Edge(start.id, assignment.id))
flowchart.add_edge(Edge(assignment.id, output.id))
flowchart.add_edge(Edge(output.id, end.id))

# build gui using layout and register callbacks
app.layout = create_layout(flowchart)

register_editor_callbacks(app, flowchart)
register_execution_callbacks(app, interpreter)
if __name__ == "__main__":
    app.run(debug=True)
