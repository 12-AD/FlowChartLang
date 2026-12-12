from dash import Dash, html
import dash_cytoscape as cyto
import dash_bootstrap_components as dbc

from stylesheet import stylesheet

app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
app.title = "FlowchartLang"

app.layout = html.Div([
    html.H1("FlowchartLang"),

    cyto.Cytoscape(
        id="flowchart",
        elements=[
            {
                "data": {"id": "start", "label": "Start"},
                "classes": "start",
            },
            {
                "data": {"id": "input", "label": "Input x"},
                "classes": "input",
            },
            {
                "data": {"id": "assignment", "label": "x = x + 1"},
                "classes": "assignment",
            },
            {
                "data": {"id": "decision", "label": "x > 5"},
                "classes": "decision",
            },
            {
                "data": {"id": "output", "label": "Output x"},
                "classes": "output",
            },
            {
                "data": {"id": "end", "label": "End"},
                "classes": "end",
            },
            {"data": {"source": "start", "target": "input"}},
            {"data": {"source": "input", "target": "assignment"}},
            {"data": {"source": "assignment", "target": "decision"}},
            {"data": {"source": "decision", "target": "output"}},
            {"data": {"source": "output", "target": "end"}},
        ],
        stylesheet=stylesheet,
        layout={"name": "breadthfirst", "directed": True},
        style={
            "width": "100%",
            "height": "80vh",
            "backgroundColor": "#222222",
        },
    ),
])

if __name__ == "__main__":
    app.run(debug=True)