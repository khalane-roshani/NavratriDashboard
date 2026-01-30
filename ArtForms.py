import streamlit as st
import pandas as pd
import plotly.express as px
import json

# Load the ArtForms and States sheets from Excel
df_artforms = pd.read_excel('ArtForms.xlsx', sheet_name='ArtForms')
df_states = pd.read_excel('ArtForms.xlsx', sheet_name='States')

# Load India states geojson
with open('india_states.geojson', 'r', encoding='utf-8') as f:
    india_states_geojson = json.load(f)

# Map OriginStateID to StateName
state_map = dict(zip(df_states['StateID'], df_states['StateName']))
df_artforms['OriginStateName'] = df_artforms['OriginStateID'].map(state_map)

# Group by OriginStateName and count art forms
state_artform_counts = df_artforms.groupby('OriginStateName').size().reset_index(name='ArtFormCount')

# Mapping of Type to emojis
type_emoji_map = {
    'Dance': '💃',
    'Music': '🎵',
    'Art': '🎨',
}

# Additional emojis for description enhancement
description_emoji = '✨'

# Page title
st.title("🎭 Art Forms of Navratri 🎉")

# Large custom description
st.markdown("""
<div style="background-color:#e6f2ff; padding: 20px; border-radius: 15px; margin-bottom: 30px; box-shadow: 3px 3px 10px #a0a0a0;">
<h2>About Navratri Art Forms</h2>
<p style="font-size:18px; color:#333;">
Navratri is celebrated with a rich variety of traditional art forms that reflect the cultural heritage of different states in India. These art forms include vibrant dances, soulful music, and intricate crafts that bring the festival to life. Each art form has its unique story and significance, showcasing the diversity and unity of Indian culture.
</p>
<p style="font-size:16px; color:#555;">
Explore the art forms below to learn more about their origins, styles, and the joy they bring to the Navratri celebrations. 🎉✨
</p>
</div>
""", unsafe_allow_html=True)

# Choropleth map of art forms by state
fig = px.choropleth(
    state_artform_counts,
    geojson=india_states_geojson,
    featureidkey='properties.ST_NM',
    locations='OriginStateName',
    color='ArtFormCount',
    color_continuous_scale='Blues',
    labels={'ArtFormCount': 'Number of Art Forms'},
    title='Number of Art Forms by State'
)
fig.update_geos(fitbounds="locations", visible=False)
st.plotly_chart(fig, use_container_width=True)

# Styling for card container
card_style = """
    background-color: #ffffff;
    border-radius: 15px;
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 5px 5px 15px #b0b0b0;
    transition: transform 0.2s;
"""

# Display art forms in a grid layout with cards
cols = st.columns(2)

for idx, row in df_artforms.iterrows():
    artform_name = row['ArtFormName']
    artform_type = row['Type']
    description = row['Description']

    emoji = type_emoji_map.get(artform_type, '🎭')

    with cols[idx % 2]:
        st.markdown(f"<div style='{card_style}'>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='color:#2c3e50;'>{emoji} {artform_name}</h3>", unsafe_allow_html=True)
        st.markdown(f"<p style='font-size:16px; color:#34495e; line-height:1.5;'>{description_emoji} {description}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
