import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# ─────────────────────────────────────────
# 1. LOAD & CLEAN DATA
# ─────────────────────────────────────────

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'sales.csv')

def load_data():
    df = pd.read_csv(DATA_PATH, encoding='utf-8', low_memory=False)
    
    # Rename kolom (sesuaikan dengan kolom kamu)
    df.columns = df.columns.str.strip()
    
    # Clean kolom Amount
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce').fillna(0)
    df['Qty'] = pd.to_numeric(df['Qty'], errors='coerce').fillna(0)
    
    # Normalize status
    df['Status_Group'] = df['Status'].apply(
        lambda x: 'Shipped' if 'Shipped' in str(x) 
        else ('Cancelled' if 'Cancelled' in str(x) else 'Other')
    )
    
    return df

df = load_data()

# ─────────────────────────────────────────
# 2. COMPUTE KPI
# ─────────────────────────────────────────

total_orders    = len(df)
total_shipped   = len(df[df['Status_Group'] == 'Shipped'])
total_cancelled = len(df[df['Status_Group'] == 'Cancelled'])
total_revenue   = df[df['Status_Group'] == 'Shipped']['Amount'].sum()
cancel_rate     = (total_cancelled / total_orders * 100) if total_orders > 0 else 0
shipped_rate    = (total_shipped / total_orders * 100) if total_orders > 0 else 0

# ─────────────────────────────────────────
# 3. COMPUTE CHART DATA
# ─────────────────────────────────────────

shipped_df   = df[df['Status_Group'] == 'Shipped']
cancelled_df = df[df['Status_Group'] == 'Cancelled']

# Top 10 Terlaris (by Qty)
top10_sold = (
    shipped_df.groupby('SKU')['Qty']
    .sum().reset_index()
    .sort_values('Qty', ascending=False)
    .head(10)
)

# 10 Paling Tidak Laku
bottom10_sold = (
    shipped_df.groupby('SKU')['Qty']
    .sum().reset_index()
    .sort_values('Qty', ascending=True)
    .head(10)
)

# 10 Produk Cancelled Terbanyak
top10_cancelled = (
    cancelled_df.groupby('SKU')['Status']
    .count().reset_index()
    .rename(columns={'Status': 'Cancel_Count'})
    .sort_values('Cancel_Count', ascending=False)
    .head(10)
)

# 10 Produk Shipped Terbanyak (by Order Count)
top10_shipped = (
    shipped_df.groupby('SKU')['Status']
    .count().reset_index()
    .rename(columns={'Status': 'Ship_Count'})
    .sort_values('Ship_Count', ascending=False)
    .head(10)
)

# ─────────────────────────────────────────
# 4. COLOR PALETTE
# ─────────────────────────────────────────

COLOR_BLUE    = '#38bdf8'
COLOR_GREEN   = '#4ade80'
COLOR_RED     = '#f87171'
COLOR_YELLOW  = '#fbbf24'
COLOR_PURPLE  = '#a78bfa'
BG_DARK       = '#1e293b'
BG_CHART      = '#0f172a'
TEXT_COLOR    = '#f1f5f9'
GRID_COLOR    = '#334155'

CHART_LAYOUT = dict(
    paper_bgcolor=BG_DARK,
    plot_bgcolor=BG_CHART,
    font=dict(color=TEXT_COLOR, size=11),
    margin=dict(l=10, r=10, t=40, b=10),
    xaxis=dict(gridcolor=GRID_COLOR, showgrid=True),
    yaxis=dict(gridcolor=GRID_COLOR, showgrid=True),
)

# ─────────────────────────────────────────
# 5. BUILD CHARTS
# ─────────────────────────────────────────

def make_top10_sold_chart():
    fig = px.bar(
        top10_sold.sort_values('Qty'),
        x='Qty', y='SKU',
        orientation='h',
        color='Qty',
        color_continuous_scale='Blues',
        title='🏆 Top 10 Produk Terlaris',
        labels={'Qty': 'Total Qty', 'SKU': 'Produk'}
    )
    fig.update_layout(**CHART_LAYOUT)
    fig.update_coloraxes(showscale=False)
    return fig

def make_bottom10_chart():
    fig = px.bar(
        bottom10_sold.sort_values('Qty', ascending=False),
        x='Qty', y='SKU',
        orientation='h',
        color='Qty',
        color_continuous_scale='Reds',
        title='📉 10 Produk Paling Tidak Laku',
        labels={'Qty': 'Total Qty', 'SKU': 'Produk'}
    )
    fig.update_layout(**CHART_LAYOUT)
    fig.update_coloraxes(showscale=False)
    return fig

def make_top10_cancelled_chart():
    fig = px.bar(
        top10_cancelled.sort_values('Cancel_Count'),
        x='Cancel_Count', y='SKU',
        orientation='h',
        color='Cancel_Count',
        color_continuous_scale='Oranges',
        title='❌ Top 10 Produk Cancelled Terbanyak',
        labels={'Cancel_Count': 'Jumlah Cancel', 'SKU': 'Produk'}
    )
    fig.update_layout(**CHART_LAYOUT)
    fig.update_coloraxes(showscale=False)
    return fig

def make_top10_shipped_chart():
    fig = px.bar(
        top10_shipped.sort_values('Ship_Count'),
        x='Ship_Count', y='SKU',
        orientation='h',
        color='Ship_Count',
        color_continuous_scale='Greens',
        title='🚚 Top 10 Produk Shipped Terbanyak',
        labels={'Ship_Count': 'Jumlah Shipped', 'SKU': 'Produk'}
    )
    fig.update_layout(**CHART_LAYOUT)
    fig.update_coloraxes(showscale=False)
    return fig

def make_pie_chart():
    labels = ['Shipped', 'Cancelled', 'Other']
    values = [
        len(df[df['Status_Group'] == 'Shipped']),
        len(df[df['Status_Group'] == 'Cancelled']),
        len(df[df['Status_Group'] == 'Other']),
    ]
    colors = [COLOR_GREEN, COLOR_RED, COLOR_YELLOW]
    
    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.55,
        marker=dict(colors=colors, line=dict(color=BG_DARK, width=2)),
        textinfo='label+percent',
        textfont=dict(color=TEXT_COLOR, size=12),
    )])
    
    fig.update_layout(
        title='📊 Persentase Status Order',
        paper_bgcolor=BG_DARK,
        plot_bgcolor=BG_DARK,
        font=dict(color=TEXT_COLOR),
        margin=dict(l=10, r=10, t=40, b=10),
        showlegend=True,
        legend=dict(
            font=dict(color=TEXT_COLOR),
            bgcolor=BG_DARK,
        )
    )
    
    fig.add_annotation(
        text=f"{shipped_rate:.1f}%<br>Shipped",
        x=0.5, y=0.5,
        font=dict(size=16, color=COLOR_GREEN, family='Segoe UI'),
        showarrow=False
    )
    return fig

# ─────────────────────────────────────────
# 6. INSIGHT TEXT
# ─────────────────────────────────────────

def get_insights():
    top_sku    = top10_sold.iloc[0]['SKU'] if len(top10_sold) > 0 else 'N/A'
    top_qty    = top10_sold.iloc[0]['Qty'] if len(top10_sold) > 0 else 0
    bottom_sku = bottom10_sold.iloc[0]['SKU'] if len(bottom10_sold) > 0 else 'N/A'
    cancel_sku = top10_cancelled.iloc[0]['SKU'] if len(top10_cancelled) > 0 else 'N/A'
    cancel_num = top10_cancelled.iloc[0]['Cancel_Count'] if len(top10_cancelled) > 0 else 0
    ship_sku   = top10_shipped.iloc[0]['SKU'] if len(top10_shipped) > 0 else 'N/A'

    insight_cancel_level = (
        "✅ Cancel rate < 5% — sangat sehat!" if cancel_rate < 5
        else ("⚠️ Cancel rate 5–10% — perlu investigasi." if cancel_rate < 10
              else "🚨 Cancel rate > 10% — ada masalah serius!")
    )

    return {
        'top10':      f"Produk {top_sku} adalah yang paling laris dengan {int(top_qty)} unit terjual. "
                      f"Pertimbangkan untuk prioritaskan restock, iklan, dan bundling produk ini.",
        'bottom10':   f"Produk {bottom_sku} adalah yang paling sedikit terjual. "
                      f"Evaluasi harga, foto listing, atau lakukan clearance sale untuk produk slow-moving.",
        'cancelled':  f"Produk {cancel_sku} paling banyak dibatalkan sebanyak {int(cancel_num)} kali. "
                      f"Cek akurasi stok, waktu pengiriman, dan kualitas listing produk tersebut.",
        'shipped':    f"Produk {ship_sku} paling sering berhasil dikirim. "
                      f"Jadikan produk ini sebagai benchmark performa listing dan fulfillment.",
        'pie':        f"{insight_cancel_level} "
                      f"Total {total_shipped:,} dari {total_orders:,} order berhasil shipped ({shipped_rate:.1f}%). "
                      f"Cancel rate saat ini: {cancel_rate:.1f}%.",
    }

insights = get_insights()

# ─────────────────────────────────────────
# 7. DASH APP LAYOUT
# ─────────────────────────────────────────

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.DARKLY],
    suppress_callback_exceptions=True
)
server = app.server  # untuk gunicorn

app.title = "Sales Dashboard"

def kpi_card(title, value, color=COLOR_BLUE, prefix='', suffix=''):
    return html.Div([
        html.Div(f"{prefix}{value}{suffix}", className='kpi-value',
                 style={'color': color}),
        html.Div(title, className='kpi-label'),
    ], className='kpi-card')

def chart_card(chart_id, insight_text):
    return html.Div([
        dcc.Graph(id=chart_id, config={'displayModeBar': False}),
        html.Div([
            html.Div("💡 Insight", className='insight-title'),
            html.Div(insight_text),
        ], className='insight-box'),
    ], className='chart-card')

app.layout = html.Div([
    
    # ── HEADER ──────────────────────────────
    html.Div([
        html.H1("📦 Sales Dashboard", className='header-title'),
        html.P("Analisis performa penjualan — Top Produk, Cancel Rate & Shipped Rate",
               className='header-subtitle'),
    ], className='dashboard-header'),
    
    # ── KPI CARDS ───────────────────────────
    dbc.Container([
        dbc.Row([
            dbc.Col(kpi_card("Total Order",    f"{total_orders:,}",
                             color=COLOR_BLUE),   md=3),
            dbc.Col(kpi_card("Total Revenue",  f"{total_revenue:,.0f}",
                             color=COLOR_GREEN, prefix='Rp '), md=3),
            dbc.Col(kpi_card("Shipped Rate",   f"{shipped_rate:.1f}",
                             color=COLOR_GREEN, suffix='%'),   md=3),
            dbc.Col(kpi_card("Cancel Rate",    f"{cancel_rate:.1f}",
                             color=COLOR_RED,   suffix='%'),   md=3),
        ], className='g-3 mb-4'),
        
        # ── ROW 1: Top10 Terlaris + Top10 Shipped ──
        dbc.Row([
            dbc.Col(chart_card('chart-top10-sold',     insights['top10']),     md=6),
            dbc.Col(chart_card('chart-top10-shipped',  insights['shipped']),   md=6),
        ], className='g-3'),
        
        # ── ROW 2: Bottom10 + Top10 Cancelled ──────
        dbc.Row([
            dbc.Col(chart_card('chart-bottom10',       insights['bottom10']),  md=6),
            dbc.Col(chart_card('chart-top10-cancel',   insights['cancelled']), md=6),
        ], className='g-3 mt-2'),
        
        # ── ROW 3: Pie Chart ────────────────────────
        dbc.Row([
            dbc.Col(chart_card('chart-pie', insights['pie']), md=6),
            dbc.Col(html.Div([
                html.Div([
                    html.H5("📋 Ringkasan Status Order",
                            style={'color': COLOR_BLUE, 'marginBottom': '15px'}),
                    html.Hr(style={'borderColor': GRID_COLOR}),
                    dbc.Table([
                        html.Tbody([
                            html.Tr([
                                html.Td("✅ Total Shipped"),
                                html.Td(f"{total_shipped:,}",
                                        style={'color': COLOR_GREEN,
                                               'fontWeight': '700',
                                               'textAlign': 'right'}),
                            ]),
                            html.Tr([
                                html.Td("❌ Total Cancelled"),
                                html.Td(f"{total_cancelled:,}",
                                        style={'color': COLOR_RED,
                                               'fontWeight': '700',
                                               'textAlign': 'right'}),
                            ]),
                            html.Tr([
                                html.Td("📦 Total Order"),
                                html.Td(f"{total_orders:,}",
                                        style={'color': COLOR_BLUE,
                                               'fontWeight': '700',
                                               'textAlign': 'right'}),
                            ]),
                            html.Tr([
                                html.Td("💰 Total Revenue"),
                                html.Td(f"Rp {total_revenue:,.0f}",
                                        style={'color': COLOR_YELLOW,
                                               'fontWeight': '700',
                                               'textAlign': 'right'}),
                            ]),
                        ])
                    ], dark=True, bordered=False, hover=True),
                ], className='chart-card', style={'height': '100%'}),
            ]), md=6),
        ], className='g-3 mt-2'),
        
        html.Br(),
        html.Footer(
            "Sales Dashboard © 2024 — Built with Python Dash + Docker",
            style={'textAlign': 'center', 'color': GRID_COLOR,
                   'padding': '20px', 'fontSize': '0.8rem'}
        ),
    ], fluid=True),
    
], style={'minHeight': '100vh'})

# ─────────────────────────────────────────
# 8. CALLBACKS
# ─────────────────────────────────────────

@app.callback(
    Output('chart-top10-sold',    'figure'),
    Output('chart-bottom10',      'figure'),
    Output('chart-top10-cancel',  'figure'),
    Output('chart-top10-shipped', 'figure'),
    Output('chart-pie',           'figure'),
    Input('chart-top10-sold',     'id'),
)
def update_charts(_):
    return (
        make_top10_sold_chart(),
        make_bottom10_chart(),
        make_top10_cancelled_chart(),
        make_top10_shipped_chart(),
        make_pie_chart(),
    )

# ─────────────────────────────────────────
# 9. RUN
# ─────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=8050)
