import json

import plotly.graph_objects as go

# Cargar datos
with open("datos/sankey-datasets/energy/energy.json", "r") as f:
    data = json.load(f)

nodes = data["nodes"]
links = data["links"]

# Extraer nombres de nodos
node_labels = [node["name"] for node in nodes]

# Extraer fuentes, destinos y valores
link_sources = [link["source"] for link in links]
link_targets = [link["target"] for link in links]
link_values = [link["value"] for link in links]

# Crear diagrama de Sankey
fig = go.Figure(
    data=[
        go.Sankey(
            node=dict(
                pad=15,
                thickness=20,
                line=dict(color="black", width=0.5),
                label=node_labels,
            ),
            link=dict(source=link_sources, target=link_targets, value=link_values),
        )
    ]
)

fig.update_layout(title_text="Energy Flow Sankey Diagram", font_size=10)

# Guardar imagen
fig.write_image("imagenes/sankey_energy.png")

# Guardar visualización interactiva como HTML para GitHub Pages
fig.write_html("imagenes/sankey_energy.html")

# Mostrar figura interactiva (opcional)
fig.show()
