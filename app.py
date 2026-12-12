"""
Original Demo: http://js.cytoscape.org/demos/visual-style/
"""
import dash
from dash import html
import dash_bootstrap_components as dbc
import dash_cytoscape as cyto
from stylesheet import stylesheet

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])
server = app.server


elements = [
    {
        "data": {
            "id": "j",
            "name": "Jerry",
            "weight": 65,
            "faveColor": "#6FB1FC",
            "faveShape": "triangle",
        }
    },
    {
        "data": {
            "id": "e",
            "name": "Elaine",
            "weight": 45,
            "faveColor": "#EDA1ED",
            "faveShape": "ellipse",
        }
    },
    {
        "data": {
            "id": "k",
            "name": "Kramer",
            "weight": 75,
            "faveColor": "#86B342",
            "faveShape": "octagon",
        }
    },
    {
        "data": {
            "id": "g",
            "name": "George",
            "weight": 70,
            "faveColor": "#F5A45D",
            "faveShape": "rectangle",
        }
    },
    {"data": {"source": "j", "target": "e", "faveColor": "#6FB1FC", "strength": 90}},
    {"data": {"source": "j", "target": "k", "faveColor": "#6FB1FC", "strength": 70}},
    {"data": {"source": "j", "target": "g", "faveColor": "#6FB1FC", "strength": 80}},
    {"data": {"source": "e", "target": "j", "faveColor": "#EDA1ED", "strength": 95}},
    {
        "data": {"source": "e", "target": "k", "faveColor": "#EDA1ED", "strength": 60},
        "classes": "questionable",
    },
    {"data": {"source": "k", "target": "j", "faveColor": "#86B342", "strength": 100}},
    {"data": {"source": "k", "target": "e", "faveColor": "#86B342", "strength": 100}},
    {"data": {"source": "k", "target": "g", "faveColor": "#86B342", "strength": 100}},
    {"data": {"source": "g", "target": "j", "faveColor": "#F5A45D", "strength": 90}},
]

# App
app.layout = html.Div(
    [
        cyto.Cytoscape(
            id="cytoscape",
            elements=elements,
            layout={"name": "cose", "padding": 10},
            stylesheet=stylesheet,
            style={
            "width": "100%",
            "height": "600px",
            "backgroundColor": "#222222"
            },
        )
    ]
)

if __name__ == "__main__":
    app.run(debug=True)
