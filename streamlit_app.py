from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR / 'src'))

from opsdash import config, io, transform  # noqa: E402

RAW_PATH = BASE_DIR / 'data' / 'raw' / 'sample_production.csv'
PROCESSED_PATH = BASE_DIR / 'data' / 'processed' / 'kpi_daily.csv'

st.set_page_config(page_title='Operational KPI Dashboard', layout='wide')

st.markdown(
    '''
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap');
    html, body, [class*='css'] {
        font-family: 'Space Grotesk', sans-serif;
    }
    .hero {
        padding: 24px 28px;
        border-radius: 18px;
        background: linear-gradient(135deg, #FAD7A1 0%, #FDEBD0 45%, #E8F0FF 100%);
        border: 1px solid #F2D7B8;
        margin-bottom: 16px;
    }
    .hero-title {
        font-size: 28px;
        font-weight: 700;
        margin-bottom: 6px;
        color: #1F2A44;
    }
    .hero-subtitle {
        font-size: 15px;
        color: #44536A;
    }
    </style>
    ''',
    unsafe_allow_html=True,
)
st.markdown(
    '''
    <div class='hero'>
        <div class='hero-title'>Operational Performance and KPI Analytics</div>
        <div class='hero-subtitle'>OEE, downtime, scrap, and delivery health by plant and line</div>
    </div>
    ''',
    unsafe_allow_html=True,
)

@st.cache_data
def load_daily():
    targets = config.load_targets()
    if PROCESSED_PATH.exists():
        daily = pd.read_csv(PROCESSED_PATH, parse_dates=['date'])
    else:
        raw = io.load_raw(RAW_PATH)
        daily = transform.aggregate_daily(raw, targets)
    if 'flag_oee' not in daily.columns:
        daily = transform.add_flags(daily, targets)
    return daily, targets

daily, targets = load_daily()

if daily.empty:
    st.warning('No data available.')
    st.stop()

min_date = daily['date'].min().date()
max_date = daily['date'].max().date()

st.sidebar.header('Filters')
date_range = st.sidebar.date_input(
    'Date range',
    (min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

plants = sorted(daily['plant'].unique().tolist())
lines = sorted(daily['line'].unique().tolist())

selected_plants = st.sidebar.multiselect('Plant', plants, default=plants)
selected_lines = st.sidebar.multiselect('Line', lines, default=lines)

if isinstance(date_range, tuple):
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = daily[
    (daily['date'].dt.date >= start_date)
    & (daily['date'].dt.date <= end_date)
    & (daily['plant'].isin(selected_plants))
    & (daily['line'].isin(selected_lines))
].copy()

if filtered.empty:
    st.info('No data matches the filters.')
    st.stop()

summary = transform.summarize_kpis(filtered)


def format_pct(value: float) -> str:
    return f'{value * 100:.1f}%'


def format_num(value: float) -> str:
    return f'{value:.1f}'


def render_metric(col, label, value, target=None, higher_is_better=True, fmt='pct'):
    if fmt == 'pct':
        display = format_pct(value)
    else:
        display = format_num(value)

    delta = None
    if target is not None:
        diff = value - target if higher_is_better else target - value
        delta = format_pct(diff) if fmt == 'pct' else f'{diff:+.2f}'
    col.metric(label, display, delta)


kpi_cols = st.columns(4)
render_metric(kpi_cols[0], 'OEE', summary['oee'], targets.get('oee'))
render_metric(kpi_cols[1], 'Availability', summary['availability'], targets.get('availability'))
render_metric(kpi_cols[2], 'Performance', summary['performance'], targets.get('performance'))
render_metric(kpi_cols[3], 'Quality', summary['quality'], targets.get('quality'))

kpi_cols = st.columns(4)
render_metric(
    kpi_cols[0],
    'Scrap Rate',
    summary['scrap_rate'],
    targets.get('scrap_rate'),
    higher_is_better=False,
)
render_metric(
    kpi_cols[1],
    'Downtime %',
    summary['downtime_pct'],
    targets.get('downtime_pct'),
    higher_is_better=False,
)
render_metric(
    kpi_cols[2],
    'On-Time Delivery',
    summary['on_time_delivery'],
    targets.get('on_time_delivery'),
)
render_metric(
    kpi_cols[3],
    'Throughput per Hour',
    summary['throughput_per_hour'],
    targets.get('throughput_per_hour'),
    fmt='num',
)

trend = transform.rollup(filtered, ['date'])
fig_trend = px.line(
    trend,
    x='date',
    y='oee',
    markers=True,
    title='OEE trend',
)
fig_trend.update_yaxes(tickformat='.0%')
st.plotly_chart(fig_trend, use_container_width=True)

loss = transform.rollup(filtered, ['plant', 'line'])
loss_sorted = loss.sort_values('downtime_minutes', ascending=False)
fig_loss = px.bar(
    loss_sorted,
    x='line',
    y='downtime_minutes',
    color='plant',
    title='Downtime minutes by line',
)
st.plotly_chart(fig_loss, use_container_width=True)

fig_scatter = px.scatter(
    filtered,
    x='scrap_rate',
    y='performance',
    color='line',
    size='units_produced',
    hover_data=['plant', 'date'],
    title='Scrap rate vs performance',
)
fig_scatter.update_xaxes(tickformat='.0%')
fig_scatter.update_yaxes(tickformat='.0%')
st.plotly_chart(fig_scatter, use_container_width=True)

flag_cols = [col for col in filtered.columns if col.startswith('flag_')]
if flag_cols:
    flagged = filtered[filtered[flag_cols].any(axis=1)]
    if not flagged.empty:
        st.subheader('Flags and risks')
        display_cols = [
            'date',
            'plant',
            'line',
            'oee',
            'scrap_rate',
            'downtime_pct',
            'on_time_delivery',
        ]
        st.dataframe(flagged[display_cols].sort_values('oee'))
