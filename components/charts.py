import plotly.graph_objects as go
import plotly.express as px

def apply_custom_theme(fig, layout):
    """Applies the custom SaaS theme to a plotly figure."""
    fig.update_layout(layout)
    return fig

def create_indicator(title, value, colors, reference=None):
    """Creates a plotly indicator."""
    fig = go.Figure(go.Indicator(
        mode = "number+delta" if reference else "number",
        value = value,
        title = {"text": title, "font": {"color": colors["text_muted"], "size": 14}},
        number = {"font": {"color": colors["text_title"], "size": 36}},
        delta = {"reference": reference, "position": "top", "valueformat": ".1f", 
                 "increasing": {"color": colors.get("success", "#45A29E")}, "decreasing": {"color": colors.get("danger", "#FF3D00")}} if reference else None,
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=30, b=10),
        height=120
    )
    return fig
