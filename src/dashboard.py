import sys
from pathlib import Path

from dash import Dash, Input, Output, dcc, html
import plotly.graph_objects as go

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.main import build_market_snapshot

THEMES = {
    "dark": ("#101827", "#f0f4fa", "#1d2b40", "plotly_dark"),
    "light": ("#eef3f8", "#17263b", "#ffffff", "plotly_white"),
}


def create_base_100_figure(snapshot, theme="dark", show_benchmark=True):
    figure = go.Figure()
    for role, color in (("instrument", "#2673db"), ("benchmark", "#c65c23")):
        if role == "benchmark" and not show_benchmark:
            continue
        rows = snapshot[f"{role}_base_100"]
        figure.add_scatter(
            x=[row["date"] for row in rows],
            y=[row["value"] for row in rows],
            name=snapshot[role]["ticker"],
            mode="lines",
            line={"color": color, "width": 3},
        )
    figure.add_hline(y=100, line_dash="dot")
    figure.update_layout(
        template=THEMES[theme][3],
        title="Évolution comparée en base 100",
        xaxis_title="Date",
        yaxis_title="Base 100",
        hovermode="x unified",
    )
    return figure


def render_header(snapshot):
    return [
        html.H1("MarketPulse"),
        html.P(f'{snapshot["provider"]} | {snapshot["period"]} | {snapshot["frequency"]}'),
    ]


def render_kpis(snapshot, surface):
    rows = snapshot["instrument_base_100"]
    values = [
        (snapshot["instrument"]["ticker"], f'{snapshot["instrument_return"]:+.2f} %'),
        (snapshot["benchmark"]["ticker"], f'{snapshot["benchmark_return"]:+.2f} %'),
        ("Performance relative", f'{snapshot["relative_performance"]:+.2f} pts'),
        ("Période observée", f'{len(rows)} dates communes · {rows[0]["date"]} au {rows[-1]["date"]}'),
    ]
    return [
        html.Div([html.Div(label), html.Strong(value, style={"fontSize": "1.25rem"})],
                 style={"background": surface, "padding": "1rem", "borderRadius": "8px"})
        for label, value in values
    ]


def create_app(snapshot=None):
    if snapshot is None:
        snapshot = build_market_snapshot()
    app = Dash(__name__)
    app.title = "MarketPulse"
    app.layout = html.Main([
        html.Header(render_header(snapshot)),
        html.Div([
            html.Button("Thème clair", id="theme-toggle-btn", n_clicks=0),
            dcc.Checklist(
                options=[{"label": "Benchmark", "value": "benchmark"}],
                value=["benchmark"],
                id="benchmark-toggle",
            ),
        ], style={"display": "flex", "gap": "1rem", "alignItems": "center"}),
        html.Div(id="kpis", style={
            "display": "grid",
            "gridTemplateColumns": "repeat(auto-fit, minmax(185px, 1fr))",
            "gap": "1rem",
            "margin": "1rem 0",
        }),
        dcc.Graph(id="base-100", responsive=True),
    ], id="marketpulse")

    @app.callback(
        Output("marketpulse", "style"),
        Output("kpis", "children"),
        Output("base-100", "figure"),
        Output("theme-toggle-btn", "children"),
        Input("theme-toggle-btn", "n_clicks"),
        Input("benchmark-toggle", "value"),
    )
    def refresh(clicks, options):
        theme = "light" if clicks % 2 else "dark"
        background, foreground, surface, _ = THEMES[theme]
        style = {
            "background": background,
            "color": foreground,
            "padding": "1.5rem",
            "minHeight": "100vh",
            "fontFamily": "system-ui, sans-serif",
        }
        figure = create_base_100_figure(snapshot, theme, "benchmark" in options)
        return style, render_kpis(snapshot, surface), figure, (
            "Thème sombre" if theme == "light" else "Thème clair"
        )

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=8050)
