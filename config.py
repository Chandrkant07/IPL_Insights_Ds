"""
Configuration file for IPL Performance Analytics & Predictive Insights
Contains customizable settings and parameters
"""

# Application Configuration
APP_CONFIG = {
    "title": "IPL Performance Analytics & Predictive Insights",
    "icon": "🏏",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Data Configuration
DATA_CONFIG = {
    "file_path": "Cricket_data.csv",
    "required_columns": [
        "season", "home_team", "away_team", "winner", 
        "toss_won", "venue_name", "start_date"
    ],
    "optional_columns": [
        "decision", "1st_inning_score", "2nd_inning_score",
        "home_runs", "away_runs", "home_overs", "away_overs"
    ]
}

# Visualization Configuration
VIZ_CONFIG = {
    "color_schemes": {
        "primary": "#1f77b4",
        "secondary": "#2c3e50", 
        "success": "#11998e",
        "warning": "#f093fb",
        "info": "#4facfe"
    },
    "chart_themes": {
        "default": "plotly",
        "dark": "plotly_dark",
        "white": "plotly_white"
    }
}

# Machine Learning Configuration
ML_CONFIG = {
    "models": {
        "Random Forest": {
            "n_estimators": 100,
            "random_state": 42,
            "max_depth": 10
        },
        "Gradient Boosting": {
            "random_state": 42,
            "n_estimators": 100,
            "learning_rate": 0.1
        },
        "Logistic Regression": {
            "random_state": 42,
            "max_iter": 1000
        }
    },
    "test_size": 0.2,
    "random_state": 42,
    "min_samples_for_training": 100
}

# Performance Metrics Configuration
METRICS_CONFIG = {
    "team_metrics": [
        "Total_Matches",
        "Total_Wins", 
        "Win_Rate",
        "Home_Win_Rate",
        "Away_Win_Rate",
        "Toss_Win_Rate",
        "Home_Advantage"
    ],
    "venue_metrics": [
        "Total_Matches",
        "Home_Advantage_Rate",
        "Toss_Impact_Rate"
    ],
    "season_metrics": [
        "Total_Matches",
        "home_advantage",
        "toss_decision_impact",
        "home_run_rate",
        "away_run_rate"
    ]
}

# UI Configuration
UI_CONFIG = {
    "page_sections": [
        "🏠 Overview",
        "📈 Team Performance", 
        "🏟️ Venue Analysis",
        "📅 Season Trends",
        "🔮 Predictive Analytics",
        "💡 Insights & Recommendations"
    ],
    "chart_height": 400,
    "table_height": 300
}

# Feature Engineering Configuration
FEATURE_CONFIG = {
    "new_features": [
        "toss_decision_impact",
        "home_advantage", 
        "home_run_rate",
        "away_run_rate",
        "match_type"
    ],
    "categorical_encodings": {
        "toss_decision_impact": {"High": 1, "Low": 0},
        "home_advantage": {"Yes": 1, "No": 0}
    }
}

# Export Configuration
EXPORT_CONFIG = {
    "supported_formats": ["csv", "json", "xlsx"],
    "default_format": "csv",
    "include_metadata": True
}
