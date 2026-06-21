# Theme configuration for the SmartCart Dashboard

# Original Base Colors
DEFAULT_COLORS = {
    "primary": "#8A2BE2",      # Purple
    "secondary": "#00FFFF",    # Cyan
    "accent_1": "#FF3366",     # Pink/Red accent
    "accent_2": "#F5D300",     # Yellow accent
    "background_dark": "#0B0C10",
    "card_dark": "#1F2833",
    "text_main": "#C5C6C7",
    "text_muted": "#8A8D93",
    "success": "#45A29E",      # Teal
    "warning": "#FFEA00",
    "danger": "#FF3D00"
}

def create_plotly_layout(colors, bg_color, paper_bg="rgba(0,0,0,0)"):
    return {
        "layout": {
            "paper_bgcolor": paper_bg,
            "plot_bgcolor": "rgba(0,0,0,0)",
            "font": {
                "family": "Inter, sans-serif",
                "color": colors["text_main"]
            },
            "title": {
                "font": {"size": 22, "color": colors["text_title"], "family": "Inter, sans-serif"},
                "x": 0.05,
                "xanchor": "left"
            },
            "xaxis": {
                "gridcolor": colors["grid_color"],
                "zerolinecolor": colors["zeroline_color"],
                "tickfont": {"color": colors["text_muted"]}
            },
            "yaxis": {
                "gridcolor": colors["grid_color"],
                "zerolinecolor": colors["zeroline_color"],
                "tickfont": {"color": colors["text_muted"]}
            },
            "margin": dict(l=40, r=40, t=80, b=40),
            "hovermode": "closest",
            "legend": {
                "orientation": "h",
                "yanchor": "bottom",
                "y": 1.02,
                "xanchor": "right",
                "x": 1,
                "font": {"color": colors["text_muted"]}
            },
            "colorway": colors["colorway"]
        }
    }

THEMES = {
    "Dark": {
        "colors": {
            "primary": "#FF6B00",      # Orange
            "secondary": "#00FFFF",    # Cyan
            "accent_1": "#FF00FF",     # Magenta
            "accent_2": "#8A2BE2",     # Purple
            "accent_3": "#1E90FF",     # Blue
            "background": "#1E1E1E",
            "card_bg": "rgba(24, 24, 28, 0.6)",
            "card_border": "rgba(255, 255, 255, 0.05)",
            "text_main": "#E0E0E0",
            "text_title": "#FFFFFF",
            "text_muted": "#8A8D93",
            "grid_color": "rgba(255,255,255,0.05)",
            "zeroline_color": "rgba(255,255,255,0.1)",
            "colorway": ["#4ade80", "#38bdf8", "#facc15", "#f87171", "#8A2BE2"],
            "heatmap_scale": [[0, '#207575'], [0.5, '#E0F7FA'], [1, '#8C3A2B']],
            "success": "#45A29E",
            "warning": "#FFEA00",
            "danger": "#FF3D00"
        }
    },
    "Light": {
        "colors": {
            "primary": "#FF6B00",      # Orange
            "secondary": "#009999",    # Darker Cyan
            "accent_1": "#CC00CC",     # Darker Magenta
            "accent_2": "#6A1B9A",     # Darker Purple
            "accent_3": "#005CE6",     # Darker Blue
            "background": "#F0F2F6",
            "card_bg": "#FFFFFF",
            "card_border": "rgba(0, 0, 0, 0.1)",
            "text_main": "#333333",
            "text_title": "#111111",
            "text_muted": "#666666",
            "grid_color": "rgba(0,0,0,0.05)",
            "zeroline_color": "rgba(0,0,0,0.1)",
            "colorway": ["#009999", "#CC00CC", "#FF6B00", "#6A1B9A", "#005CE6"],
            "heatmap_scale": [[0, '#F0F2F6'], [0.33, '#00FFFF'], [0.66, '#FF00FF'], [1, '#FF6B00']],
            "success": "#45A29E",
            "warning": "#FFEA00",
            "danger": "#FF3D00"
        }
    },
    "Default": {
        "colors": {
            "primary": "#8A2BE2",
            "secondary": "#00FFFF",
            "accent_1": "#FF3366",
            "accent_2": "#F5D300",
            "accent_3": "#45A29E",
            "background": "#1a1525",
            "card_bg": "rgba(31, 40, 51, 0.4)",
            "card_border": "rgba(255, 255, 255, 0.08)",
            "text_main": "#C5C6C7",
            "text_title": "#FFFFFF",
            "text_muted": "#8A8D93",
            "grid_color": "rgba(255,255,255,0.05)",
            "zeroline_color": "rgba(255,255,255,0.1)",
            "colorway": ["#8A2BE2", "#00FFFF", "#FF3366", "#F5D300", "#45A29E"],
            "heatmap_scale": [[0, '#1a1525'], [0.5, '#8A2BE2'], [1, '#00FFFF']],
            "success": "#45A29E",
            "warning": "#FFEA00",
            "danger": "#FF3D00"
        }
    }
}

for t in THEMES:
    THEMES[t]["plotly"] = create_plotly_layout(THEMES[t]["colors"], THEMES[t]["colors"]["background"])

# For backward compatibility during migration
PLOTLY_THEME = THEMES["Dark"]["plotly"]
COLORS = THEMES["Dark"]["colors"]
