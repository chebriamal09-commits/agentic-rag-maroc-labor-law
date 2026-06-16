from graph import app

graph_png = app.get_graph().draw_mermaid_png()

with open("graph.png", "wb") as f:
    f.write(graph_png)

print("Graph généré avec succès !")