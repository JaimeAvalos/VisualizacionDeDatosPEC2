import os

import pandas as pd
import plotly.graph_objects as go
from plotly.colors import n_colors

# Leer el archivo CSV desde la carpeta /datos
csv_path = os.path.join("datos", "GlobalLandTemperaturesByCity.csv")
df = pd.read_csv(csv_path)

# Filtrar por ciudad Madrid
df_madrid = df[df["City"] == "Madrid"].copy()
df_madrid = df_madrid.dropna(subset=["AverageTemperature", "dt"])
df_madrid.describe()

# Convertir la columna 'dt' a año
df_madrid["year"] = pd.to_datetime(df_madrid["dt"]).dt.year

# Filtrar años con suficientes datos (al menos 10 registros)
year_counts = df_madrid["year"].value_counts()
valid_years = year_counts[year_counts > 10].index.sort_values()
year_list = valid_years[-20:]  # Los últimos 20 años con datos

df_madrid = df_madrid[df_madrid["year"].isin(year_list)]

colors = n_colors(
    "rgb(5, 200, 200)", "rgb(200, 10, 10)", len(year_list), colortype="rgb"
)

fig = go.Figure()
for i, (year, color) in enumerate(zip(year_list, colors)):
    data_line = df_madrid[df_madrid["year"] == year]["AverageTemperature"].values
    fig.add_trace(
        go.Violin(
            x=data_line,
            line_color="black",
            name=str(year),
            fillcolor=color,
            points=False,
            width=3,
            opacity=1,
            side="negative",
            orientation="h",
        )
    )

fig.data = fig.data[::-1]
fig.update_layout(
    legend_traceorder="reversed",
    yaxis_autorange="reversed",
    showlegend=False,
    title="Ridgeline Chart: Temperatura media mensual en Madrid por año",
    xaxis_title="Temperatura media mensual (°C)",
    width=900,
    height=900,
    plot_bgcolor="#fff",
)

fig.write_html("imagenes/ridgeline_madrid.html")
fig.write_image("imagenes/ridgeline_madrid.png")
fig.show()
