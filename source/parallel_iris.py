import plotly.graph_objects as go
import seaborn as sns

# Cargar el dataset iris
iris = sns.load_dataset("iris")

# Mapear especies a valores numéricos para el color
species_map = {species: i for i, species in enumerate(iris["species"].unique())}
iris["species_num"] = iris["species"].map(species_map)

fig = go.Figure(
    data=go.Parcoords(
        line=dict(
            color=iris["species_num"],
            colorscale=[[0, "blue"], [0.5, "green"], [1, "red"]],
            showscale=True,
            cmin=0,
            cmax=2,
            colorbar=dict(
                tickvals=[0, 1, 2], ticktext=list(species_map.keys()), title="Especie"
            ),
        ),
        dimensions=[
            dict(label="Longitud Sépalo", values=iris["sepal_length"]),
            dict(label="Ancho Sépalo", values=iris["sepal_width"]),
            dict(label="Longitud Pétalo", values=iris["petal_length"]),
            dict(label="Ancho Pétalo", values=iris["petal_width"]),
        ],
    )
)

fig.update_layout(title="Parallel Coordinates Plot - Iris Dataset")
fig.write_image("imagenes/parallel_iris.png")
fig.write_html("imagenes/parallel_iris.html")
fig.show()
