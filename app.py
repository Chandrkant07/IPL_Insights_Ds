import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="IPL Performance Analytics & Predictive Insights",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .section-header {
        font-size: 2rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 3px solid #3498db;
        padding-bottom: 0.5rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .insight-box {
        background: #f8f9fa;
        border-left: 5px solid #3498db;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .success-metric {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        text-align: center;
        font-weight: bold;
    }
    .warning-metric {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        text-align: center;
        font-weight: bold;
    }
    .info-metric {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        text-align: center;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and preprocess the IPL dataset"""
    try:
        df = pd.read_csv('Cricket_data.csv')
        
        # Data cleaning and preprocessing
        df = df.dropna(subset=['season', 'home_team', 'away_team', 'winner'])
        df = df[df['season'].notna()]
        df['season'] = df['season'].astype(int)
        
        # Clean team names
        df['home_team'] = df['home_team'].str.strip()
        df['away_team'] = df['away_team'].str.strip()
        df['winner'] = df['winner'].str.strip()
        
        # Convert date columns
        df['start_date'] = pd.to_datetime(df['start_date'], errors='coerce')
        df['end_date'] = pd.to_datetime(df['end_date'], errors='coerce')
        
        # Create additional features
        df['toss_decision_impact'] = df.apply(lambda x: 1 if x['toss_won'] == x['winner'] else 0, axis=1)
        df['home_advantage'] = df.apply(lambda x: 1 if x['home_team'] == x['winner'] else 0, axis=1)
        
        # Calculate run rate and other metrics
        df['home_run_rate'] = df['home_runs'] / df['home_overs'].replace(0, np.nan)
        df['away_run_rate'] = df['away_runs'] / df['away_overs'].replace(0, np.nan)
        
        # Create match type (regular vs playoff)
        df['match_type'] = df['description'].apply(lambda x: 'Playoff' if any(word in str(x).lower() for word in ['qualifier', 'eliminator', 'final']) else 'Regular')
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return pd.DataFrame()

def create_team_performance_metrics(df):
    """Create comprehensive team performance metrics"""
    team_stats = []
    
    for team in df['home_team'].unique():
        if pd.isna(team):
            continue
            
        # Home matches
        home_matches = df[df['home_team'] == team]
        home_wins = home_matches[home_matches['winner'] == team].shape[0]
        
        # Away matches
        away_matches = df[df['away_team'] == team]
        away_wins = away_matches[away_matches['winner'] == team].shape[0]
        
        total_matches = home_matches.shape[0] + away_matches.shape[0]
        total_wins = home_wins + away_wins
        
        # Toss statistics
        toss_wins = df[df['toss_won'] == team].shape[0]
        toss_win_rate = (toss_wins / total_matches * 100) if total_matches > 0 else 0
        
        # Home advantage
        home_win_rate = (home_wins / home_matches.shape[0] * 100) if home_matches.shape[0] > 0 else 0
        away_win_rate = (away_wins / away_matches.shape[0] * 100) if away_matches.shape[0] > 0 else 0
        
        team_stats.append({
            'Team': team,
            'Total_Matches': total_matches,
            'Total_Wins': total_wins,
            'Win_Rate': (total_wins / total_matches * 100) if total_matches > 0 else 0,
            'Home_Win_Rate': home_win_rate,
            'Away_Win_Rate': away_win_rate,
            'Toss_Win_Rate': toss_win_rate,
            'Home_Advantage': home_win_rate - away_win_rate
        })
    
    return pd.DataFrame(team_stats).sort_values('Win_Rate', ascending=False)

def create_venue_analysis(df):
    """Analyze venue performance"""
    venue_stats = df.groupby('venue_name').agg({
        'id': 'count',
        'home_advantage': 'mean',
        'toss_decision_impact': 'mean'
    }).rename(columns={'id': 'Total_Matches'})
    
    venue_stats['Home_Advantage_Rate'] = venue_stats['home_advantage'] * 100
    venue_stats['Toss_Impact_Rate'] = venue_stats['toss_decision_impact'] * 100
    
    return venue_stats.sort_values('Total_Matches', ascending=False)

def create_season_analysis(df):
    """Analyze performance across seasons"""
    season_stats = df.groupby('season').agg({
        'id': 'count',
        'home_advantage': 'mean',
        'toss_decision_impact': 'mean',
        'home_run_rate': 'mean',
        'away_run_rate': 'mean'
    }).rename(columns={'id': 'Total_Matches'})
    
    return season_stats

def build_prediction_model(df):
    """Build machine learning model for match outcome prediction"""
    # Prepare features
    feature_columns = ['season', 'toss_decision_impact', 'home_advantage']
    
    # Create target variable (1 if home team wins, 0 if away team wins)
    df['home_team_wins'] = (df['home_team'] == df['winner']).astype(int)
    
    # Prepare data for modeling
    model_df = df[feature_columns + ['home_team_wins']].dropna()
    
    if len(model_df) < 100:
        return None, None, None
    
    X = model_df[feature_columns]
    y = model_df['home_team_wins']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train multiple models
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Gradient Boosting': GradientBoostingClassifier(random_state=42),
        'Logistic Regression': LogisticRegression(random_state=42)
    }
    
    best_model = None
    best_score = 0
    model_results = {}
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        score = accuracy_score(y_test, y_pred)
        model_results[name] = {
            'accuracy': score,
            'predictions': y_pred,
            'model': model
        }
        
        if score > best_score:
            best_score = score
            best_model = model
    
    return best_model, model_results, feature_columns

def main():
    # Header
    st.markdown('<h1 class="main-header">🏏 IPL Performance Analytics & Predictive Insights</h1>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    if df.empty:
        st.error("No data available. Please check the data file.")
        return
    
    # Sidebar
    st.sidebar.title("📊 Navigation")
    page = st.sidebar.selectbox(
        "Choose Analysis Section",
        ["🏠 Overview", "📈 Team Performance", "🏟️ Venue Analysis", "📅 Season Trends", "🔮 Predictive Analytics", "💡 Insights & Recommendations"]
    )
    
    # Overview Page
    if page == "🏠 Overview":
        st.markdown('<h2 class="section-header">Dataset Overview</h2>', unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Matches", len(df))
        
        with col2:
            st.metric("Seasons Covered", df['season'].nunique())
        
        with col3:
            st.metric("Teams", df['home_team'].nunique())
        
        with col4:
            st.metric("Venues", df['venue_name'].nunique())
        
        # Data summary
        st.markdown('<h3 class="section-header">Data Summary</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Top Teams by Matches Played")
            team_matches = pd.concat([df['home_team'], df['away_team']]).value_counts().head(10)
            fig = px.bar(x=team_matches.index, y=team_matches.values, 
                        title="Teams by Total Matches Played",
                        labels={'x': 'Team', 'y': 'Matches'})
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Matches by Season")
            season_matches = df['season'].value_counts().sort_index()
            fig = px.line(x=season_matches.index, y=season_matches.values,
                         title="Matches Played by Season",
                         labels={'x': 'Season', 'y': 'Matches'})
            st.plotly_chart(fig, use_container_width=True)
        
        # Recent matches
        st.subheader("Recent Matches")
        recent_matches = df[['season', 'home_team', 'away_team', 'winner', 'venue_name', 'start_date']].tail(10)
        st.dataframe(recent_matches, use_container_width=True)
    
    # Team Performance Page
    elif page == "📈 Team Performance":
        st.markdown('<h2 class="section-header">Team Performance Analysis</h2>', unsafe_allow_html=True)
        
        team_metrics = create_team_performance_metrics(df)
        
        # Top performers
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="success-metric">Best Win Rate</div>', unsafe_allow_html=True)
            best_team = team_metrics.iloc[0]
            st.write(f"**{best_team['Team']}**: {best_team['Win_Rate']:.1f}%")
        
        with col2:
            st.markdown('<div class="info-metric">Most Matches</div>', unsafe_allow_html=True)
            most_matches = team_metrics.loc[team_metrics['Total_Matches'].idxmax()]
            st.write(f"**{most_matches['Team']}**: {most_matches['Total_Matches']} matches")
        
        with col3:
            st.markdown('<div class="warning-metric">Best Home Advantage</div>', unsafe_allow_html=True)
            best_home = team_metrics.loc[team_metrics['Home_Advantage'].idxmax()]
            st.write(f"**{best_home['Team']}**: {best_home['Home_Advantage']:.1f}%")
        
        # Team performance charts
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(team_metrics.head(10), x='Team', y='Win_Rate',
                        title="Top 10 Teams by Win Rate",
                        color='Win_Rate',
                        color_continuous_scale='Viridis')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.scatter(team_metrics, x='Home_Win_Rate', y='Away_Win_Rate',
                           hover_data=['Team', 'Total_Matches'],
                           title="Home vs Away Win Rate",
                           labels={'Home_Win_Rate': 'Home Win Rate (%)', 'Away_Win_Rate': 'Away Win Rate (%)'})
            fig.add_shape(type="line", x0=0, y0=0, x1=100, y1=100, line=dict(dash="dash", color="red"))
            st.plotly_chart(fig, use_container_width=True)
        
        # Detailed team statistics
        st.subheader("Detailed Team Statistics")
        st.dataframe(team_metrics, use_container_width=True)
    
    # Venue Analysis Page
    elif page == "🏟️ Venue Analysis":
        st.markdown('<h2 class="section-header">Venue Performance Analysis</h2>', unsafe_allow_html=True)
        
        venue_stats = create_venue_analysis(df)
        
        # Venue insights
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="success-metric">Most Active Venue</div>', unsafe_allow_html=True)
            most_active = venue_stats.iloc[0]
            st.write(f"**{most_active.name}**: {most_active['Total_Matches']} matches")
        
        with col2:
            st.markdown('<div class="info-metric">Highest Home Advantage</div>', unsafe_allow_html=True)
            best_home_venue = venue_stats.loc[venue_stats['Home_Advantage_Rate'].idxmax()]
            st.write(f"**{best_home_venue.name}**: {best_home_venue['Home_Advantage_Rate']:.1f}%")
        
        with col3:
            st.markdown('<div class="warning-metric">Toss Impact</div>', unsafe_allow_html=True)
            toss_impact = venue_stats.loc[venue_stats['Toss_Impact_Rate'].idxmax()]
            st.write(f"**{toss_impact.name}**: {toss_impact['Toss_Impact_Rate']:.1f}%")
        
        # Venue charts
        col1, col2 = st.columns(2)
        
        with col1:
            top_venues = venue_stats.head(10)
            fig = px.bar(top_venues, x=top_venues.index, y='Total_Matches',
                        title="Top 10 Venues by Match Count",
                        labels={'x': 'Venue', 'y': 'Total Matches'})
            fig.update_layout(xaxis_tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.scatter(venue_stats, x='Home_Advantage_Rate', y='Toss_Impact_Rate',
                           size='Total_Matches',
                           hover_data=[venue_stats.index],
                           title="Home Advantage vs Toss Impact by Venue",
                           labels={'Home_Advantage_Rate': 'Home Advantage (%)', 'Toss_Impact_Rate': 'Toss Impact (%)'})
            st.plotly_chart(fig, use_container_width=True)
        
        # Venue details
        st.subheader("Venue Statistics")
        st.dataframe(venue_stats, use_container_width=True)
    
    # Season Trends Page
    elif page == "📅 Season Trends":
        st.markdown('<h2 class="section-header">Seasonal Trends Analysis</h2>', unsafe_allow_html=True)
        
        season_stats = create_season_analysis(df)
        
        # Season insights
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown('<div class="success-metric">Most Active Season</div>', unsafe_allow_html=True)
            most_active_season = season_stats.loc[season_stats['Total_Matches'].idxmax()]
            st.write(f"**{most_active_season.name}**: {most_active_season['Total_Matches']} matches")
        
        with col2:
            st.markdown('<div class="info-metric">Highest Home Advantage</div>', unsafe_allow_html=True)
            best_home_season = season_stats.loc[season_stats['home_advantage'].idxmax()]
            st.write(f"**{best_home_season.name}**: {best_home_season['home_advantage']*100:.1f}%")
        
        with col3:
            st.markdown('<div class="warning-metric">Toss Impact Peak</div>', unsafe_allow_html=True)
            toss_peak = season_stats.loc[season_stats['toss_decision_impact'].idxmax()]
            st.write(f"**{toss_peak.name}**: {toss_peak['toss_decision_impact']*100:.1f}%")
        
        # Season trends charts
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.line(season_stats, x=season_stats.index, y='Total_Matches',
                         title="Matches Played by Season",
                         labels={'x': 'Season', 'y': 'Total Matches'})
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            fig.add_trace(
                go.Scatter(x=season_stats.index, y=season_stats['home_advantage']*100, name="Home Advantage"),
                secondary_y=False,
            )
            fig.add_trace(
                go.Scatter(x=season_stats.index, y=season_stats['toss_decision_impact']*100, name="Toss Impact"),
                secondary_y=True,
            )
            fig.update_layout(
                title_text="Home Advantage vs Toss Impact Over Time",
                xaxis_title="Season",
                yaxis_title="Home Advantage (%)",
                yaxis2_title="Toss Impact (%)"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Run rate trends
        st.subheader("Run Rate Trends by Season")
        fig = px.line(season_stats, x=season_stats.index, y=['home_run_rate', 'away_run_rate'],
                     title="Average Run Rates by Season",
                     labels={'x': 'Season', 'y': 'Run Rate'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Predictive Analytics Page
    elif page == "🔮 Predictive Analytics":
        st.markdown('<h2 class="section-header">Match Outcome Prediction</h2>', unsafe_allow_html=True)
        
        # Build prediction model
        with st.spinner("Building prediction models..."):
            best_model, model_results, feature_columns = build_prediction_model(df)
        
        if best_model is not None:
            # Model performance
            st.subheader("Model Performance Comparison")
            
            col1, col2, col3 = st.columns(3)
            
            for i, (name, results) in enumerate(model_results.items()):
                with [col1, col2, col3][i]:
                    st.metric(f"{name} Accuracy", f"{results['accuracy']:.3f}")
            
            # Feature importance
            if hasattr(best_model, 'feature_importances_'):
                st.subheader("Feature Importance")
                importance_df = pd.DataFrame({
                    'Feature': feature_columns,
                    'Importance': best_model.feature_importances_
                }).sort_values('Importance', ascending=False)
                
                fig = px.bar(importance_df, x='Feature', y='Importance',
                           title="Feature Importance in Match Outcome Prediction")
                st.plotly_chart(fig, use_container_width=True)
            
            # Prediction interface
            st.subheader("Predict Match Outcome")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                season = st.selectbox("Season", sorted(df['season'].unique()))
            
            with col2:
                toss_impact = st.selectbox("Toss Decision Impact", [0, 1], format_func=lambda x: "High" if x else "Low")
            
            with col3:
                home_advantage = st.selectbox("Home Advantage", [0, 1], format_func=lambda x: "Yes" if x else "No")
            
            if st.button("Predict Match Outcome"):
                prediction_input = np.array([[season, toss_impact, home_advantage]])
                prediction = best_model.predict(prediction_input)[0]
                probability = best_model.predict_proba(prediction_input)[0]
                
                if prediction == 1:
                    st.success(f"🏠 **Home Team Wins** (Probability: {probability[1]:.2%})")
                else:
                    st.success(f"✈️ **Away Team Wins** (Probability: {probability[0]:.2%})")
        else:
            st.error("Insufficient data for model training. Please ensure the dataset has enough complete records.")
    
    # Insights & Recommendations Page
    elif page == "💡 Insights & Recommendations":
        st.markdown('<h2 class="section-header">Key Insights & Strategic Recommendations</h2>', unsafe_allow_html=True)
        
        # Calculate key insights
        team_metrics = create_team_performance_metrics(df)
        venue_stats = create_venue_analysis(df)
        season_stats = create_season_analysis(df)
        
        # Key Insights
        st.subheader("🔍 Key Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="insight-box">
                <h4>🏆 Team Performance Insights</h4>
                <ul>
                    <li><strong>Best Performing Team:</strong> {} with {:.1f}% win rate</li>
                    <li><strong>Most Consistent:</strong> {} with {} total matches</li>
                    <li><strong>Home Advantage Leader:</strong> {} with {:.1f}% advantage</li>
                </ul>
            </div>
            """.format(
                team_metrics.iloc[0]['Team'], team_metrics.iloc[0]['Win_Rate'],
                team_metrics.loc[team_metrics['Total_Matches'].idxmax()]['Team'],
                team_metrics.loc[team_metrics['Total_Matches'].idxmax()]['Total_Matches'],
                team_metrics.loc[team_metrics['Home_Advantage'].idxmax()]['Team'],
                team_metrics.loc[team_metrics['Home_Advantage'].idxmax()]['Home_Advantage']
            ), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="insight-box">
                <h4>🏟️ Venue Insights</h4>
                <ul>
                    <li><strong>Most Active Venue:</strong> {} with {} matches</li>
                    <li><strong>Highest Home Advantage:</strong> {} with {:.1f}%</li>
                    <li><strong>Toss Impact:</strong> {} has {:.1f}% toss influence</li>
                </ul>
            </div>
            """.format(
                venue_stats.index[0], int(venue_stats.iloc[0]['Total_Matches']),
                venue_stats.loc[venue_stats['Home_Advantage_Rate'].idxmax()].name,
                venue_stats.loc[venue_stats['Home_Advantage_Rate'].idxmax()]['Home_Advantage_Rate'],
                venue_stats.loc[venue_stats['Toss_Impact_Rate'].idxmax()].name,
                venue_stats.loc[venue_stats['Toss_Impact_Rate'].idxmax()]['Toss_Impact_Rate']
            ), unsafe_allow_html=True)
        
        # Strategic Recommendations
        st.subheader("📋 Strategic Recommendations")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="insight-box">
                <h4>🎯 For Team Management</h4>
                <ul>
                    <li>Focus on home ground preparation</li>
                    <li>Analyze toss decision strategies</li>
                    <li>Study successful team combinations</li>
                    <li>Invest in venue-specific training</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="insight-box">
                <h4>📊 For Data Analysts</h4>
                <ul>
                    <li>Monitor seasonal performance trends</li>
                    <li>Track venue-specific metrics</li>
                    <li>Analyze player impact factors</li>
                    <li>Build predictive models</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="insight-box">
                <h4>🏆 For Strategy Teams</h4>
                <ul>
                    <li>Leverage home advantage data</li>
                    <li>Optimize toss decision making</li>
                    <li>Plan venue-specific strategies</li>
                    <li>Use predictive insights</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        # Performance Factors
        st.subheader("📈 Key Performance Factors")
        
        # Calculate factor importance
        factors = {
            'Home Advantage': df['home_advantage'].mean() * 100,
            'Toss Decision Impact': df['toss_decision_impact'].mean() * 100,
            'Venue Familiarity': venue_stats['Home_Advantage_Rate'].mean(),
            'Seasonal Consistency': season_stats['home_advantage'].std() * 100
        }
        
        fig = px.bar(x=list(factors.keys()), y=list(factors.values()),
                    title="Impact of Key Performance Factors",
                    labels={'x': 'Factor', 'y': 'Impact (%)'})
        st.plotly_chart(fig, use_container_width=True)
        
        # Future Recommendations
        st.subheader("🚀 Future Analysis Recommendations")
        
        st.markdown("""
        <div class="insight-box">
            <h4>Recommended Next Steps</h4>
            <ol>
                <li><strong>Player Performance Analysis:</strong> Deep dive into individual player statistics and their impact on match outcomes</li>
                <li><strong>Weather Impact Study:</strong> Analyze how weather conditions affect match results and team strategies</li>
                <li><strong>Real-time Prediction System:</strong> Build a live prediction system that updates during matches</li>
                <li><strong>Venue Optimization:</strong> Study pitch conditions and their influence on different playing styles</li>
                <li><strong>Team Chemistry Analysis:</strong> Examine how team combinations and player partnerships affect performance</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
