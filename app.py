from dash import Dash, html
import dash_cytoscape as cyto
import dash_bootstrap_components as dbc

from graph import Flowchart
from models import Node, Edge, NodeType
from stylesheet import stylesheet
from gui_utils import flowchart_to_dash_elements


app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
app.title = "FlowchartLang"
# temp flowchart for testing

flowchart = Flowchart()

start = Node(NodeType.START)
assignment = Node(NodeType.ASSIGNMENT, "x = 5")
output = Node(NodeType.OUTPUT, "x * 2")
end = Node(NodeType.END)

for node in [start, assignment, output, end]:
    flowchart.add_node(node)

flowchart.add_edge(Edge(start.id, assignment.id))
flowchart.add_edge(Edge(assignment.id, output.id))
flowchart.add_edge(Edge(output.id, end.id))

# l

app.layout = html.Div([
    html.H1("FlowchartLang"),
    
    dbc.ButtonGroup([
        dbc.Button("Start", id="add-start", color="success"), # these names like success, danger, etc... corespond to a color in the docs
        dbc.Button("End", id="add-end", color="danger"),
        dbc.Button("Assignment", id="add-assignment", color="primary"),
        dbc.Button("Decision", id="add-decision", color="warning"),
        dbc.Button("Input", id="add-input", color="info"),
        dbc.Button("Output", id="add-output", color="secondary"),
    ]),

    cyto.Cytoscape(
        id="flowchart",
        elements=flowchart_to_dash_elements(flowchart),
        stylesheet=stylesheet,
        layout={"name": "breadthfirst", "directed": True},
        wheelSensitivity=0.2,
        style={
            "width": "100%",
            "height": "80vh",
            "backgroundColor": "#222222",
        },
    ),
])

if __name__ == "__main__":
    app.run(debug=True)