import streamlit as st
import pandas as pd
import plotly.express as px

# Custom CSS for styling
st.markdown("""
<style>
    .state-card {
        background-color: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        border-left: 5px solid #FAD637;
    }
    .state-title {
        font-size: 18px;
        font-weight: bold;
        color: #4B0082;
    }
    .crowd-info {
        font-size: 14px;
        color: #333;
    }
    .navratri-info {
        font-size: 14px;
        color: #666;
        margin-top: 10px;
    }
    .art-forms {
        font-size: 14px;
        color: #333;
        margin-top: 10px;
    }
    .art-forms ul {
        list-style-type: none;
        padding-left: 0;
    }
    .art-forms li {
        margin-bottom: 5px;
    }
</style>
""", unsafe_allow_html=True)

# --- Load data from Excel ---
df = pd.read_excel('ArtForms.xlsx', sheet_name='Festivities')
df2 = pd.read_excel('ArtForms.xlsx', sheet_name='States')

# --- Clean 'EstimatedCrowd' column ---
# Remove commas and convert to int
df['EstimatedCrowd'] = df['EstimatedCrowd'].replace({',': ''}, regex=True).astype(int)

# --- Merge df with df2 ---
# Assuming both have a common column like 'StateID'
merged = pd.merge(df, df2, on='StateID')

# --- Group by StateName and sum EstimatedCrowd ---
grouped = merged.groupby('StateName')['EstimatedCrowd'].sum().reset_index()

# Optional: sort descending
grouped = grouped.sort_values(by='EstimatedCrowd', ascending=False)

# # Title and Description
# st.markdown("""
# Explore the estimated crowd sizes for Navratri celebrations across different states in India. 
# The pie chart below visualizes the distribution of attendees, while the sections below highlight unique Navratri traditions in each state.
# """)



# Dictionary of Navratri info for states (based on common knowledge)
navratri_info = {
    'Gujarat': '🕺 Famous for Garba and Dandiya dances, vibrant processions, and traditional attire.',
    'Maharashtra': '🏮 Celebrated with Dahi Handi, where teams compete to break pots of curd and money.', 
    'West Bengal': '🪔 Durga Puja is the highlight, with grand pandals, idols, and cultural performances.', 
    'Kerala': '📚 Vidyarambham ceremony marks the start of education for children.', 
    'Rajasthan': '🐪 Ghoomar dance and traditional folk performances in colorful Rajasthani outfits.', 
    'Uttar Pradesh': '🎨 Ram Lila enactments and fairs with local crafts and sweets.', 
    'Karnataka': '🔔 Gombe Habba (Doll Festival) and traditional music and dance.', 
    'Tamil Nadu': '🎭 Golu displays with dolls and classical dance performances.', 
    'Punjab': '🥁 Bhangra and Gidda dances, with community feasts and bonfires.', 
    'Madhya Pradesh': '🎪 Tribal dances and fairs celebrating local deities.',
    'Andhra Pradesh': '🎉 Bathukamma festival with colorful flower arrangements and devotional songs by women.',
    'Telangana': '🌸 Bathukamma is the main celebration, where women dance around flower stacks.',
    'Haryana': '🙏 Observed with fasting and Kanya Pujan (worship of young girls as goddesses).',
    'Bihar': '🪔 Devotees observe fasts and celebrate Durga Puja with cultural performances and fairs.',
    'Odisha': '🎊 Known for Durga Puja with traditional rituals, large idols, and folk performances.',
    'Jharkhand': '🔥 Navratri and Durga Puja with local tribal influences and community gatherings.',
    'Assam': '🎶 Celebrated with Durga Puja, music, dance, and community feasts.',
    'Manipur': '💃 Celebrations include traditional Manipuri dance and worship of local deities.',
    'Meghalaya': '🎐 Small community celebrations, often blended with local tribal traditions.',
    'Mizoram': '🕯️ Observed in urban areas with Durga Puja among the non-tribal population.',
    'Nagaland': '🌾 Celebrated modestly among Hindu communities, mostly in towns and cities.',
    'Tripura': '🌟 Grand Durga Puja celebrations with large pandals and idol immersion processions.',
    'Sikkim': '🏔️ Celebrated mostly in Hindu Nepali communities with pujas and cultural events.',
    'Goa': '🎨 Navratri includes temple rituals, dance, and art exhibitions.',
    'Chhattisgarh': '🪕 Tribal communities celebrate with traditional dances, songs, and local deities.',
    'Uttarakhand': '🌄 Celebrated with folk traditions, Ram Lila plays, and temple rituals.',
    'Delhi': '🏛️ Huge Ram Lila performances, Durga Puja pandals, and cultural shows across the city.',
    'Ladakh': '🕉️ Minimal observance; celebrations are mostly among migrant Hindu communities.',
    'Jammu and Kashmir': '🕌 Navratri is celebrated in Jammu with Mata Vaishno Devi pilgrimage and local rituals.',
    'Puducherry': '🌺 Tamil-style Golu displays and temple festivities.',
    'Chandigarh': '🎈 Community Garba nights and Ram Lila shows in neighborhoods.',
    'Andaman and Nicobar Islands': '🌊 Celebrated among mainland settlers with Garba, Dandiya, and pujas.',
    'Dadra and Nagar Haveli and Daman and Diu': '💃 Garba and Dandiya dance events influenced by Gujarati culture.',
    'Lakshadweep': '🕌 Predominantly Muslim, so Navratri is minimally observed in small Hindu communities.'}

# Display cards for all states in navratri_info, showing estimated crowd if available
cols = st.columns(2)
col_idx = 0

all_states = sorted(navratri_info.keys())

for state in all_states:
    # Remove crowd info, replace with art forms
    art_forms = {
        'Gujarat': ['Garba Dance', 'Dandiya Raas'],
        'Maharashtra': ['Dahi Handi', 'Lavani Dance'],
        'West Bengal': ['Durga Puja Cultural Performances'],
        'Kerala': ['Vidyarambham Ceremony'],
        'Rajasthan': ['Ghoomar Dance', 'Kalbeliya Dance'],
        'Uttar Pradesh': ['Ram Lila Enactments'],
        'Karnataka': ['Gombe Habba', 'Folk Music and Dance'],
        'Tamil Nadu': ['Golu Doll Displays', 'Classical Dance'],
        'Punjab': ['Bhangra', 'Gidda'],
        'Madhya Pradesh': ['Tribal Dances', 'Fairs'],
        'Andhra Pradesh': ['Bathukamma Festival', 'Devotional Songs'],
        'Telangana': ['Bathukamma Dance'],
        'Haryana': ['Kanya Pujan', 'Fasting Rituals'],
        'Bihar': ['Durga Puja Cultural Performances'],
        'Odisha': ['Durga Puja Rituals', 'Folk Performances'],
        'Jharkhand': ['Tribal Dances', 'Community Gatherings'],
        'Assam': ['Durga Puja Music and Dance'],
        'Manipur': ['Manipuri Dance'],
        'Meghalaya': ['Tribal Traditions'],
        'Mizoram': ['Durga Puja Celebrations'],
        'Nagaland': ['Modest Hindu Celebrations'],
        'Tripura': ['Durga Puja Pandals', 'Idol Immersions'],
        'Sikkim': ['Pujas and Cultural Events'],
        'Goa': ['Temple Rituals', 'Dance', 'Art Exhibitions'],
        'Chhattisgarh': ['Tribal Dances', 'Songs'],
        'Uttarakhand': ['Folk Traditions', 'Ram Lila Plays'],
        'Delhi': ['Ram Lila Performances', 'Durga Puja Pandals'],
        'Ladakh': ['Migrant Hindu Celebrations'],
        'Jammu and Kashmir': ['Mata Vaishno Devi Pilgrimage'],
        'Puducherry': ['Golu Displays', 'Temple Festivities'],
        'Chandigarh': ['Garba Nights', 'Ram Lila Shows'],
        'Andaman and Nicobar Islands': ['Garba', 'Dandiya', 'Pujas'],
        'Dadra and Nagar Haveli and Daman and Diu': ['Garba', 'Dandiya'],
        'Lakshadweep': ['Minimal Hindu Celebrations']
    }

    arts = art_forms.get(state, ['No art forms data available'])
    arts_html = "<ul>" + "".join(f"<li>🎶 {art}</li>" for art in arts) + "</ul>"

    info = navratri_info[state]

    with cols[col_idx % 2]:
        st.markdown(f"""
        <div class="state-card">
            <div class="state-title">{state}</div>
            <div class="art-forms">{arts_html}</div>
            <div class="navratri-info">{info}</div>
        </div>
        """, unsafe_allow_html=True)

    col_idx += 1

st.markdown("---")

# Pie chart only
# st.subheader("Estimated Crowd by State")
# Define colors for the pie chart
colors = ['#F57373', '#83A0F2', '#FAFA34', '#50F250', '#B5B0B0', '#FAAE20', '#00A693', '#FC6D89', '#FFFFFF', '#A31818']

fig = px.pie(
    grouped,
    names='StateName',
    values='EstimatedCrowd',
    hole=0.4,  # for a donut chart look
    color_discrete_sequence=colors
)

st.plotly_chart(fig, use_container_width=True)

# Total Crowd
total_crowd = grouped['EstimatedCrowd'].sum()
st.markdown(f"**Total Estimated Crowd Across States:** {total_crowd:,} attendees 🧑‍🤝‍🧑")

# State-wise Navratri Information

