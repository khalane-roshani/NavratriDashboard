import streamlit as st


#Dashboard Configuration
st.set_page_config(
    page_title="NAVRATRI DASHBOARD",
    page_icon="🔱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling
st.markdown("""
<style>
                   
    h1, h2, h3 {
        font-style: bold;
        text-align: center;
        font-size: 18px;
    }    
    .goddess-card {
        background-color: rgba(255, 255, 255, 0.8);
        border-radius: 10px;
        padding: 20px;
        margin: 10px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .day1-card { background-color: #FFFFFF;} 
    .day2-card { background-color: #F57373; } 
    .day3-card { background-color: #83A0F2; } 
    .day4-card { background-color: #FAFA34; } 
    .day5-card { background-color: #50F250; } 
    .day6-card { background-color: #B5B0B0; } 
    .day7-card { background-color: #FAAE20; } 
    .day8-card { background-color: #00A693; } 
    .day9-card { background-color: #FC6D89; } 
    
    .footer {
        text-align: center;
        color: #FFFFFF;
        background-color: #A31818;
        padding: 5px;
        font-size:18px
    }

    .quote {
        font-style: italic;
        color: #4B0082;  /* Indigo */
        text-align: center;
        font-size: 18px;
    }

</style>
""", unsafe_allow_html=True)


#SideBar
st.markdown(
    """
    <style>
        /* Sidebar background gradient using home column colors */
        .css-1d391kg {
            background-color: #FAD637;
            background: linear-gradient(180deg, #FFFFFF 0%, #F57373 12.5%, #83A0F2 25%, #FAFA34 37.5%, #50F250 50%, #B5B0B0 62.5%, #FAAE20 75%, #00A693 87.5%, #FC6D89 100%);
            color: #333333;
            padding: 1rem;
            border-radius: 10px;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        /* Sidebar title styling */
        .css-1d391kg > div:first-child {
            font-size: 24px;
            font-weight: 700;
            text-align: center;
            margin-bottom: 1rem;
            color: #4B0082;
            text-shadow: 1px 1px 2px #FAAE20;
        }
        /* Radio buttons styling */
        .css-1d391kg .stRadio > div {
            background-color: rgba(255, 255, 255, 0.8);
            border-radius: 8px;
            margin-bottom: 0.5rem;
            padding: 0.5rem;
            transition: background-color 0.3s ease;
            cursor: pointer;
        }
        .css-1d391kg .stRadio > div:hover {
            background-color: #FAAE20;
            color: white;
        }
        .css-1d391kg .stRadio > div[aria-checked="true"] {
            background-color: #4B0082;
            color: white;
            font-weight: 700;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown("**NAVRATRI DASHBOARD**", unsafe_allow_html=True)

# Layout with cards

page = st.sidebar.radio("",["Home", "States", "Data"])

if page == "Home":

    st.title("🔱 Goddess Devi & Her Nine Forms 🌸")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
    <div class="goddess-card day1-card">
        <h3>🏔️ Shailaputri</h3>
        <p>Shailaputri, the daughter of the mountain king, symbolizes purity, strength, and new beginnings. She represents the power of nature and the importance of grounding oneself.</p>
        <p><strong>Embrace your roots and inner strength to start anew with confidence.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
    <div class="goddess-card day2-card">
        <h3>🧘 Brahmacharini</h3>
        <p>Brahmacharini embodies austerity, penance, and devotion. As the unmarried form of Parvati, she teaches the value of self-discipline and spiritual pursuit.</p>
        <p><strong>Cultivate discipline and devotion to achieve your goals with unwavering focus.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
    <div class="goddess-card day3-card">
        <h3>🔔 Chandraghanta</h3>
        <p>Chandraghanta symbolizes bravery, courage, and protection. Her bell destroys evil forces, representing the divine power to ward off negativity, fear, and ignorance.</p>
        <p><strong>Face challenges with courage and let your inner strength ring out to overcome obstacles.</strong></p>
    </div>
    """, unsafe_allow_html=True)
        
    st.markdown("---")
    col4, col5, col6 = st.columns(3)
    with col4:
        st.markdown("""
    <div class="goddess-card day4-card">
        <h3>☀️ Kushmanda</h3>
        <p>Kushmanda, the creator of the universe, symbolizes energy, power, and vitality. She brings light, warmth, and divine strength to dispel darkness and ignite life.</p>
        <p><strong>Harness your inner energy to create and illuminate the world around you.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
    <div class="goddess-card day5-card">
        <h3>👶 Skandamata</h3>
        <p>Skandamata, the mother of Kartikeya, embodies maternal love, care, and protection. She represents the nurturing aspect of femininity, guiding her devotees with compassion.</p>
        <p><strong>Embrace your nurturing side to care for yourself and others with compassion.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
    <div class="goddess-card day6-card">
        <h3>⚔️ Katyayani</h3>
        <p>Katyayani, the warrior goddess, destroys evil and protects righteousness. She symbolizes fierce determination, unwavering courage, and divine justice.</p>
        <p><strong>Stand up against injustice with fierce determination and protect what is right.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    col7, col8, col9 = st.columns(3)
    with col7:
        st.markdown("""
    <div class="goddess-card day7-card">
        <h3>🌑 Kalaratri</h3>
        <p>Kalaratri, the fierce destroyer of darkness and ignorance, symbolizes transformation and renewal. She brings forth the dawn after the darkest night.</p>
        <p><strong>Embrace transformation and shed ignorance to emerge stronger and wiser.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    with col8:
        st.markdown("""
    <div class="goddess-card day8-card">
        <h3>🕊️ Mahagauri</h3>
        <p>Mahagauri represents purity, peace, and serenity. Her radiant white form symbolizes the ultimate state of calm, spiritual clarity, and enlightenment.</p>
        <p><strong>Seek inner peace and purity to achieve true enlightenment and balance.</strong></p>
    </div>
    """, unsafe_allow_html=True)

    with col9:
        st.markdown("""
    <div class="goddess-card day9-card">
        <h3>✨ Siddhidatri</h3>
        <p>Siddhidatri bestows supernatural powers and fulfills desires. She represents the attainment of spiritual and material accomplishments with strength.</p>
        <p><strong>Pursue your aspirations with faith, and manifest your dreams into reality.</strong></p>
    </div>
    """, unsafe_allow_html=True)
        
    st.markdown("""
<div style="background-color: #E6E6FA; padding: 20px; border-radius: 10px; margin-top: 40px ; align:bottom">
    <p class="quote">"The strength of a woman is not measured by the impact that all her hardships in life have had on her; but the strength of a woman is measured by the extent of her refusal to allow those hardships to dictate her and who she becomes." - C. JoyBell C.</p>
    <br>
    <p class="quote">"A woman is like a tea bag – you never know how strong she is until she gets in hot water." - Eleanor Roosevelt</p>
    <br>
    <p class="quote">"Women are the real architects of society." - Harriet Beecher Stowe</p>
</div>
""", unsafe_allow_html=True)


# Footer
    st.markdown("""
<div class="footer">
    <p>🕉️ May the divine energy of Devi empower all women to achieve their Dreams. Happy Navratri! 🕉️</p>
</div>
""", unsafe_allow_html=True)

elif page == "States":
     # Title
    st.title("🎭 Navratri Celebration In India")
    import EstimatedCrowd

elif page == "Data":
    st.write("Feel free to contact us!")
    st.write("You can reach out to us via email or social media.")