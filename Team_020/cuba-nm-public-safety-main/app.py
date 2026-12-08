import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title='Cuba, NM Public Safety', layout='wide')
st.title('Cuba, NM | Public Safety Dashboard')
places = ['Cuba, NM', 'New Mexico', 'United States']
colors = ['#C7402B', '#243B54', '#2E6B4F']

def chart(title, labels, values, unit='', maximum=None, signed=False):
    text = [f'{v:+g}{unit}' if signed else f'{v:g}{unit}' for v in values]
    fig = go.Figure(go.Bar(x=labels, y=values, marker_color=[colors[i % 3] for i in range(len(values))], text=text, textposition='outside', cliponaxis=False))
    fig.update_layout(title=title, paper_bgcolor='#F7F2ED', plot_bgcolor='#F7F2ED', font_color='#243B54', showlegend=False, margin=dict(t=75,b=65,l=65,r=30), yaxis=dict(range=[0,maximum or max(values)*1.25], gridcolor='#DAD5CF'))
    st.plotly_chart(fig, use_container_width=True, config={'displaylogo':False,'toImageButtonOptions':{'format':'png','filename':title.replace(' ','_')}})

sections = ['VCRC — Violent Crime Rate Comparison','CRRTNA','PP — Population Profile','PSR','PRS','SPR']
selection = st.sidebar.radio('Select a graph', ['All graphs'] + sections)

def show(i):
    return selection in ['All graphs', sections[i]]

if show(0):
    chart('Violent Crime Rate Comparison (per 100,000 residents)', places, [927,717,359], maximum=1100)
if show(1):
    st.caption('Original CRRTNA category labels were unavailable; replace the numbered labels with the original labels.')
    chart('CRRTNA', ['Category 1','Category 2','Category 3'], [112,158,102], '%', signed=True)
if show(2):
    st.subheader('Population Profile')
    st.metric('Cuba, NM population', '462')
    chart('Median Age (years)', places, [33.6,39.4,38.9])
    chart('Poverty Rate', places, [22.5,17.8,12.5], '%')
if show(3):
    st.caption('PSR category labels and units need confirmation against the original MATLAB code.')
    chart('PSR', ['Category 1','Category 2','Category 3'], [8.0,4.4,3.3])
if show(4):
    st.caption('Replace numbered labels with the original PRS categories.')
    chart('PRS', [f'Category {i}' for i in range(1,6)], [3,4,5,5,3], maximum=6)
if show(5):
    st.caption('Replace numbered labels with the original named solutions.')
    chart('SPR — Solution Priorities', [f'Solution {i}' for i in range(1,6)], [5,4,4,3,5], maximum=6)
st.sidebar.caption('Use the camera icon above each chart to export a PNG.')
