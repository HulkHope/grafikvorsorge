import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

# Grafik im Browser öffnen
pio.renderers.default = 'browser'

# 1. DATEN generieren
def get_data():
    dates = pd.date_range(start="2004-01-01", periods=8000, freq='D')
    data = np.random.standard_normal((8000, 4)).cumsum(axis=0) + 100
    df = pd.DataFrame(data, index=dates, columns=['Vorsorge A', 'Vorsorge B', 'Vorsorge C', 'Vorsorge D'])
    return df

df = get_data()

# Funktion zur Normalisierung für einen bestimmten Zeitraum
def get_normiert_trace(jahre):
    start_datum = df.index.max() - timedelta(days=jahre * 365)
    df_slice = df[df.index >= start_datum]
    df_norm = (df_slice / df_slice.iloc[0]) * 100
    return df_norm

# 2. GRAFIK-OBJEKT ERSTELLEN
fig = go.Figure()

# Wir erstellen Datensätze für alle drei Zeiträume (alle zunächst unsichtbar außer 20J)
perioden = [20, 10, 5]
for jahre in perioden:
    df_n = get_normiert_trace(jahre)
    visible = (jahre == 20) # Nur 20 Jahre ist am Anfang sichtbar
    for col in df_n.columns:
        fig.add_trace(go.Scatter(x=df_n.index, y=df_n[col], name=col, visible=visible))

# 3. INTERAKTIVE BUTTONS (UpdateMenus) - Korrigierte Version
# --- DIESER TEIL HAT GEFEHLT: Variablen definieren ---
max_date = df.index.max()
start_20j = max_date - timedelta(days=20 * 365)
start_10j = max_date - timedelta(days=10 * 365)
start_5j = max_date - timedelta(days=5 * 365)

# 3. INTERAKTIVE BUTTONS (UpdateMenus)
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            active=0,
            x=0.5,
            xanchor="center",
            y=1.15,
            buttons=[
                dict(label="20 Jahre", method="update",
                     args=[{"visible": [True]*4 + [False]*4 + [False]*4},
                           {"title": "Vergleich: Letzte 20 Jahre",
                            "xaxis.range": [start_20j, max_date]}]),
                dict(label="10 Jahre", method="update",
                     args=[{"visible": [False]*4 + [True]*4 + [False]*4},
                           {"title": "Vergleich: Letzte 10 Jahre",
                            "xaxis.range": [start_10j, max_date]}]),
                dict(label="5 Jahre", method="update",
                     args=[{"visible": [False]*4 + [False]*4 + [True]*4},
                           {"title": "Vergleich: Letzte 5 Jahre",
                            "xaxis.range": [start_5j, max_date]}]),
            ],
        )
    ],
    template="plotly_white",
    hovermode="x unified",
    title="Vergleich Vorsorgefonds (Basis 100)",
    yaxis_title="Index (Start = 100)",
    xaxis_range=[start_20j, max_date] # Setzt den Standard-Zoom beim Laden
)

fig.add_hline(y=100, line_dash="dash", line_color="black")

# In Spyder ausführen
# fig.show() würde nur in spyder selbst gebraucht.

st.title("Analyse der Vorsorgefonds")
st.subheader("Vergleich der Wertentwicklung über verschiedene Zeiträume")

st.plotly_chart(fig) # Zeigt deine Plotly-Grafik an
st.write(df)  
