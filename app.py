"""
Olympics Data Analyzer - Streamlit Application
Comprehensive analysis of 120+ years of Olympic Games data.
"""

import streamlit as st
import pandas as pd
import os
import helper
import preprocessor
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

# --- Page Configuration ---
st.set_page_config(
    page_title="🏅 Olympics Data Analyzer",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    font-family: 'Inter', sans-serif;
}

.main-title {
    text-align: center;
    padding: 1rem 0;
}
.main-title h1 {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #f39c12 0%, #e74c3c 50%, #3498db 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.main-title p {
    color: #7f8c8d;
    font-size: 1rem;
}

.stat-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1.5rem;
    border-radius: 12px;
    text-align: center;
    color: white;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}
.stat-card .stat-value {
    font-size: 2.2rem;
    font-weight: 800;
}
.stat-card .stat-label {
    font-size: 0.9rem;
    opacity: 0.85;
    margin-top: 0.3rem;
}

.section-header {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    color: white;
    padding: 0.8rem 1.2rem;
    border-radius: 8px;
    margin: 1rem 0;
    font-size: 1.1rem;
    font-weight: 600;
}

.data-note {
    background: #fef9e7;
    border-left: 4px solid #f39c12;
    padding: 1rem 1.2rem;
    border-radius: 8px;
    margin: 1rem 0;
    color: #7d6608;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)


# --- Data Loading ---
@st.cache_data
def load_data():
    """Load and preprocess Olympic data with error handling."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    events_path = os.path.join(base_dir, 'athlete_events.csv')
    regions_path = os.path.join(base_dir, 'noc_regions.csv')
    
    errors = []
    if not os.path.exists(events_path):
        errors.append("athlete_events.csv")
    if not os.path.exists(regions_path):
        errors.append("noc_regions.csv")
    
    if errors:
        return None, errors
    
    try:
        df = pd.read_csv(events_path)
        regions = pd.read_csv(regions_path)
        df = preprocessor.preprocess(df, regions)
        return df, None
    except Exception as e:
        return None, [str(e)]


# --- Sidebar ---
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem 0;">
    <div style="font-size: 3rem;">🏅</div>
    <h2 style="margin: 0.5rem 0 0.2rem 0;">Olympic Analysis</h2>
    <p style="color: #7f8c8d; font-size: 0.85rem;">120+ Years of Olympic History</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Load data
df, data_errors = load_data()

if data_errors:
    st.markdown("""
    <div class="main-title">
        <h1>🏅 Olympics Data Analyzer</h1>
        <p>Comprehensive analysis of 120+ years of Olympic Games</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.error("⚠️ Required data files not found!")
    st.markdown("""
    ### 📥 How to Get the Dataset
    
    This application requires the **Olympic Athletes Events** dataset from Kaggle.
    
    **Steps:**
    1. Go to [Kaggle: 120 Years of Olympic History](https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results)
    2. Download the dataset (you'll need a free Kaggle account)
    3. Extract and place these files in the project directory:
       - `athlete_events.csv` — Main dataset with athlete records
       - `noc_regions.csv` — NOC to country mapping (already included)
    4. Restart the application
    
    **Missing files:** """ + ", ".join(f"`{f}`" for f in data_errors if not f.startswith("Error")))
    
    st.stop()

# --- Navigation ---
user_selection = st.sidebar.radio(
    '📊 SELECT AN OPTION',
    ('Medal Tally', 'Overall Analysis', 'Country-wise Analysis', 'Athlete-wise Analysis')
)

st.sidebar.markdown("---")
st.sidebar.info(f"📊 **Dataset Stats**\n\n"
                f"- Athletes: {df['Name'].nunique():,}\n"
                f"- Nations: {df['region'].nunique()}\n"
                f"- Events: {df['Event'].nunique()}\n"
                f"- Years: {df['Year'].min()} – {df['Year'].max()}")


# === MEDAL TALLY ===
if user_selection == 'Medal Tally':
    st.markdown("""
    <div class="main-title">
        <h1>🏅 Medal Tally</h1>
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.header('Filter Options')
    years, country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox('Select Year', years)
    selected_country = st.sidebar.selectbox('Select Country', country)
    
    if (selected_year == 'Overall') and (selected_country == 'Overall'):
        st.subheader('📊 Overall Medal Tally')
    elif (selected_year != 'Overall') and (selected_country == 'Overall'):
        st.subheader(f"🏅 Medal Tally — {selected_year} Olympics")
    elif (selected_year == 'Overall') and (selected_country != 'Overall'):
        st.subheader(f"🏅 Overall Performance — {selected_country}")
    elif (selected_year != 'Overall') and (selected_country != 'Overall'):
        st.subheader(f"🏅 {selected_country} — {selected_year} Olympics")
    
    medal_tally = helper.fetch_details(selected_year, selected_country, df)
    st.dataframe(medal_tally, use_container_width=True, hide_index=True)


# === OVERALL ANALYSIS ===
if user_selection == 'Overall Analysis':
    st.markdown("""
    <div class="main-title">
        <h1>📈 Overall Analysis</h1>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-header">🔢 Top Statistics</div>', unsafe_allow_html=True)
    
    editions = df['Year'].unique().shape[0] - 1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="stat-card"><div class="stat-value">{editions}</div><div class="stat-label">Editions</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="stat-card"><div class="stat-value">{cities}</div><div class="stat-label">Host Cities</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="stat-card"><div class="stat-value">{sports}</div><div class="stat-label">Sports</div></div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="stat-card"><div class="stat-value">{events}</div><div class="stat-label">Events</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="stat-card"><div class="stat-value">{athletes:,}</div><div class="stat-label">Athletes</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="stat-card"><div class="stat-value">{nations}</div><div class="stat-label">Nations</div></div>', unsafe_allow_html=True)

    st.markdown("---")

    st.markdown('<div class="section-header">🌍 Participating Nations Over the Years</div>', unsafe_allow_html=True)
    nation_over_time = helper.data_over_time(df, 'region')
    fig = px.line(nation_over_time, x='Editions', y='region',
                  labels={'region': 'Number of Nations'},
                  template='plotly_white')
    fig.update_traces(line=dict(color='#3498db', width=3))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">🏆 Events Over Time</div>', unsafe_allow_html=True)
    events_over_time = helper.data_over_time(df, 'Event')
    fig = px.line(events_over_time, x='Editions', y='Event',
                  labels={'Event': 'Number of Events'},
                  template='plotly_white')
    fig.update_traces(line=dict(color='#e74c3c', width=3))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">🏃 Athletes Over Editions</div>', unsafe_allow_html=True)
    athletes_over_time = helper.data_over_time(df, 'Name')
    fig = px.line(athletes_over_time, x='Editions', y='Name',
                  labels={'Name': 'Number of Athletes'},
                  template='plotly_white')
    fig.update_traces(line=dict(color='#27ae60', width=3))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">📊 Events per Sport Over the Years</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(25, 25))
    x = df.drop_duplicates(['Year', 'Event', 'Sport'])
    ax = sns.heatmap(
        x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int'),
        annot=True, cmap='YlOrRd', linewidths=0.5
    )
    st.pyplot(fig)

    st.markdown('<div class="section-header">🥇 Most Successful Athletes</div>', unsafe_allow_html=True)
    sports_list = df['Sport'].unique().tolist()
    sports_list.sort()
    sports_list.insert(0, 'Overall')
    selected_sport = st.selectbox('Select a Sport', sports_list)
    x = helper.most_successfull(df, selected_sport)
    st.dataframe(x, use_container_width=True, hide_index=True)


# === COUNTRY-WISE ANALYSIS ===
if user_selection == 'Country-wise Analysis':
    st.markdown("""
    <div class="main-title">
        <h1>🌍 Country-wise Analysis</h1>
    </div>
    """, unsafe_allow_html=True)
    
    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()
    country = st.sidebar.selectbox('Select Country', country_list)
    
    st.markdown(f'<div class="section-header">📈 {country} — Medal Tally Over the Years</div>', unsafe_allow_html=True)
    country_df = helper.yearwise_medal_tally(df, country)
    fig = px.line(country_df, x='Year', y='Medal',
                  labels={'Medal': 'Number of Medals'},
                  template='plotly_white')
    fig.update_traces(line=dict(color='#f39c12', width=3))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown(f'<div class="section-header">🏆 {country} — Excellence by Sport</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(20, 20))
    country_event = helper.Country_event_heatmap(df, country)
    if not country_event.empty:
        ax = sns.heatmap(country_event, annot=True, cmap='YlOrRd', linewidths=0.5)
        st.pyplot(fig)
    else:
        st.info(f"No medal data available for {country}")

    st.markdown(f'<div class="section-header">🌟 {country} — Most Successful Athletes</div>', unsafe_allow_html=True)
    x = helper.most_successfull_athlete_country_wise(df, country)
    if not x.empty:
        st.dataframe(x, use_container_width=True, hide_index=True)
    else:
        st.info(f"No medal-winning athletes found for {country}")


# === ATHLETE-WISE ANALYSIS ===
if user_selection == 'Athlete-wise Analysis':
    st.markdown("""
    <div class="main-title">
        <h1>🏃 Athlete-wise Analysis</h1>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-header">📊 Age Distribution of Athletes</div>', unsafe_allow_html=True)
    athlete = df.drop_duplicates(['region', 'Name'])
    x1 = athlete['Age'].dropna()
    x2 = athlete[athlete['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete[athlete['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete[athlete['Medal'] == 'Bronze']['Age'].dropna()
    
    if len(x1) > 0:
        fig = ff.create_distplot(
            [x1, x2, x3, x4],
            ['Overall Age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist'],
            show_hist=False, show_rug=False
        )
        fig.update_layout(autosize=False, width=1000, height=600, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-header">🥇 Age Distribution by Sport (Gold Medalists)</div>', unsafe_allow_html=True)
    
    sports = [
        'Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
        'Swimming', 'Badminton', 'Sailing', 'Gymnastics', 'Art Competitions',
        'Handball', 'Weightlifting', 'Wrestling', 'Water Polo', 'Hockey',
        'Rowing', 'Fencing', 'Shooting', 'Boxing', 'Taekwondo', 'Cycling',
        'Diving', 'Canoeing', 'Tennis', 'Golf', 'Softball', 'Archery',
        'Volleyball', 'Synchronized Swimming', 'Table Tennis', 'Baseball',
        'Rythmic Gymnastics', 'Rugby Sevens', 'Beach Volleyball', 'Triathlon',
        'Rugby', 'Polo', 'Ice Hockey'
    ]

    x = []
    name = []
    for sport in sports:
        temp_df = athlete[athlete['Sport'] == sport]
        gold_ages = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()
        if not gold_ages.empty:
            x.append(gold_ages)
            name.append(sport)

    if len(x) > 0:
        fig = ff.create_distplot(x, name, show_hist=False, show_rug=False)
        fig.update_layout(autosize=False, width=1000, height=600, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data available for the selected sports.")

    st.markdown('<div class="section-header">⚖️ Weight vs Height Analysis</div>', unsafe_allow_html=True)
    sports_list = df['Sport'].unique().tolist()
    sports_list.sort()
    sports_list.insert(0, 'Overall')
    selected_sport = st.selectbox('Select a Sport', sports_list)
    temp_df = helper.weight_v_height(df, selected_sport)
    fig, ax = plt.subplots(figsize=(10, 8))
    ax = sns.scatterplot(x='Weight', y='Height', hue='Medal', style='Sex', s=100, data=temp_df, alpha=0.7)
    ax.set_xlabel('Weight (kg)', fontsize=12)
    ax.set_ylabel('Height (cm)', fontsize=12)
    st.pyplot(fig)

    st.markdown('<div class="section-header">👫 Men vs Women Participation Over the Years</div>', unsafe_allow_html=True)
    final = helper.men_v_women(df)
    fig = px.line(final, x='Year', y=['Male', 'Female'],
                  labels={'value': 'Number of Athletes', 'variable': 'Gender'},
                  template='plotly_white')
    fig.update_traces(line=dict(width=3))
    st.plotly_chart(fig, use_container_width=True)


# --- Footer ---
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #95a5a6; font-size: 0.85rem; padding: 1rem 0;">
    🏅 Olympics Data Analyzer | 120+ Years of Olympic History<br>
    Built with Streamlit, Plotly, Seaborn & Pandas<br>
    Data Source: <a href="https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results" target="_blank">Kaggle</a>
</div>
""", unsafe_allow_html=True)
