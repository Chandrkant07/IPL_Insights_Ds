# 📊 IPL Performance Analytics - Calculations & Charts Documentation

## 📋 Table of Contents
1. [Data Preprocessing Calculations](#data-preprocessing-calculations)
2. [Team Performance Metrics](#team-performance-metrics)
3. [Venue Analysis Calculations](#venue-analysis-calculations)
4. [Seasonal Trends Calculations](#seasonal-trends-calculations)
5. [Machine Learning Features](#machine-learning-features)
6. [Chart Types and Names](#chart-types-and-names)
7. [Statistical Formulas](#statistical-formulas)
8. [Performance Indicators](#performance-indicators)

---

## 🔧 Data Preprocessing Calculations

### **Data Cleaning Steps:**
```python
# 1. Remove incomplete records
df = df.dropna(subset=['season', 'home_team', 'away_team', 'winner'])

# 2. Convert data types
df['season'] = df['season'].astype(int)
df['start_date'] = pd.to_datetime(df['start_date'], errors='coerce')

# 3. Clean team names
df['home_team'] = df['home_team'].str.strip()
df['away_team'] = df['away_team'].str.strip()
df['winner'] = df['winner'].str.strip()
```

### **Feature Engineering Calculations:**

#### **1. Toss Decision Impact**
```python
df['toss_decision_impact'] = df.apply(
    lambda x: 1 if x['toss_won'] == x['winner'] else 0, axis=1
)
```
- **Formula**: Binary indicator (1 if toss winner = match winner, 0 otherwise)
- **Purpose**: Measures how often winning the toss leads to winning the match

#### **2. Home Advantage**
```python
df['home_advantage'] = df.apply(
    lambda x: 1 if x['home_team'] == x['winner'] else 0, axis=1
)
```
- **Formula**: Binary indicator (1 if home team wins, 0 otherwise)
- **Purpose**: Measures home ground advantage

#### **3. Run Rate Calculations**
```python
df['home_run_rate'] = df['home_runs'] / df['home_overs'].replace(0, np.nan)
df['away_run_rate'] = df['away_runs'] / df['away_overs'].replace(0, np.nan)
```
- **Formula**: Runs per over = Total Runs ÷ Total Overs
- **Purpose**: Measures batting efficiency

#### **4. Match Type Classification**
```python
df['match_type'] = df['description'].apply(
    lambda x: 'Playoff' if any(word in str(x).lower() 
    for word in ['qualifier', 'eliminator', 'final']) else 'Regular'
)
```
- **Formula**: Text classification based on match description
- **Purpose**: Distinguishes between regular and playoff matches

---

## 📈 Team Performance Metrics

### **1. Total Matches**
```python
total_matches = home_matches.shape[0] + away_matches.shape[0]
```
- **Formula**: Count of home matches + Count of away matches
- **Unit**: Number of matches

### **2. Total Wins**
```python
total_wins = home_wins + away_wins
```
- **Formula**: Home wins + Away wins
- **Unit**: Number of wins

### **3. Win Rate**
```python
win_rate = (total_wins / total_matches * 100) if total_matches > 0 else 0
```
- **Formula**: (Total Wins ÷ Total Matches) × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **4. Home Win Rate**
```python
home_win_rate = (home_wins / home_matches.shape[0] * 100) if home_matches.shape[0] > 0 else 0
```
- **Formula**: (Home Wins ÷ Home Matches) × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **5. Away Win Rate**
```python
away_win_rate = (away_wins / away_matches.shape[0] * 100) if away_matches.shape[0] > 0 else 0
```
- **Formula**: (Away Wins ÷ Away Matches) × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **6. Toss Win Rate**
```python
toss_win_rate = (toss_wins / total_matches * 100) if total_matches > 0 else 0
```
- **Formula**: (Toss Wins ÷ Total Matches) × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **7. Home Advantage Factor**
```python
home_advantage = home_win_rate - away_win_rate
```
- **Formula**: Home Win Rate - Away Win Rate
- **Unit**: Percentage points
- **Range**: -100 to +100
- **Interpretation**: Positive values indicate home advantage

---

## 🏟️ Venue Analysis Calculations

### **1. Total Matches at Venue**
```python
venue_stats = df.groupby('venue_name').agg({'id': 'count'})
```
- **Formula**: Count of matches played at each venue
- **Unit**: Number of matches

### **2. Home Advantage Rate**
```python
home_advantage_rate = df.groupby('venue_name')['home_advantage'].mean() * 100
```
- **Formula**: (Home Team Wins ÷ Total Matches at Venue) × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **3. Toss Impact Rate**
```python
toss_impact_rate = df.groupby('venue_name')['toss_decision_impact'].mean() * 100
```
- **Formula**: (Toss Winner = Match Winner) ÷ Total Matches × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **4. Venue Performance Score**
```python
venue_score = (home_advantage_rate * 0.6) + (toss_impact_rate * 0.4)
```
- **Formula**: Weighted average of home advantage (60%) and toss impact (40%)
- **Unit**: Score (0-100)
- **Purpose**: Overall venue performance indicator

---

## 📅 Seasonal Trends Calculations

### **1. Matches per Season**
```python
season_matches = df.groupby('season').agg({'id': 'count'})
```
- **Formula**: Count of matches in each season
- **Unit**: Number of matches

### **2. Average Home Advantage by Season**
```python
season_home_advantage = df.groupby('season')['home_advantage'].mean() * 100
```
- **Formula**: (Home Team Wins ÷ Total Matches) × 100 per season
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **3. Average Toss Impact by Season**
```python
season_toss_impact = df.groupby('season')['toss_decision_impact'].mean() * 100
```
- **Formula**: (Toss Winner = Match Winner) ÷ Total Matches × 100 per season
- **Unit**: Percentage (%)
- **Range**: 0-100%

### **4. Average Run Rate by Season**
```python
season_home_run_rate = df.groupby('season')['home_run_rate'].mean()
season_away_run_rate = df.groupby('season')['away_run_rate'].mean()
```
- **Formula**: Average runs per over across all matches in season
- **Unit**: Runs per over
- **Range**: Typically 6-12 runs per over

### **5. Season Performance Index**
```python
performance_index = (season_home_advantage * 0.3) + (season_toss_impact * 0.2) + 
                   ((season_home_run_rate + season_away_run_rate) / 2 * 0.5)
```
- **Formula**: Weighted combination of home advantage, toss impact, and run rates
- **Unit**: Composite score
- **Purpose**: Overall season performance indicator

---

## 🤖 Machine Learning Features

### **Feature Engineering for ML Models:**

#### **1. Season Feature**
```python
season_feature = df['season']
```
- **Type**: Integer
- **Range**: 2008-2023 (IPL seasons)
- **Purpose**: Captures temporal trends

#### **2. Toss Decision Impact Feature**
```python
toss_impact_feature = df['toss_decision_impact']
```
- **Type**: Binary (0 or 1)
- **Formula**: 1 if toss winner = match winner, 0 otherwise
- **Purpose**: Measures toss influence

#### **3. Home Advantage Feature**
```python
home_advantage_feature = df['home_advantage']
```
- **Type**: Binary (0 or 1)
- **Formula**: 1 if home team wins, 0 otherwise
- **Purpose**: Measures venue advantage

#### **4. Target Variable**
```python
df['home_team_wins'] = (df['home_team'] == df['winner']).astype(int)
```
- **Type**: Binary (0 or 1)
- **Formula**: 1 if home team wins, 0 if away team wins
- **Purpose**: Prediction target

### **Model Performance Metrics:**

#### **1. Accuracy**
```python
accuracy = accuracy_score(y_test, y_pred)
```
- **Formula**: (Correct Predictions ÷ Total Predictions) × 100
- **Unit**: Percentage (%)
- **Range**: 0-100%

#### **2. Feature Importance**
```python
feature_importance = model.feature_importances_
```
- **Formula**: Model-specific importance scores
- **Unit**: Relative importance (0-1)
- **Purpose**: Identifies most influential features

---

## 📊 Chart Types and Names

### **1. Overview Section Charts**

#### **Chart 1: Teams by Total Matches Played**
- **Type**: Bar Chart
- **Data**: Team names vs Match count
- **Chart Name**: "Teams by Total Matches Played"
- **X-axis**: Team names
- **Y-axis**: Number of matches
- **Purpose**: Shows most active teams

#### **Chart 2: Matches by Season**
- **Type**: Line Chart
- **Data**: Season vs Match count
- **Chart Name**: "Matches Played by Season"
- **X-axis**: Season (year)
- **Y-axis**: Number of matches
- **Purpose**: Shows IPL growth over time

### **2. Team Performance Section Charts**

#### **Chart 3: Top 10 Teams by Win Rate**
- **Type**: Bar Chart with Color Gradient
- **Data**: Team names vs Win rate percentage
- **Chart Name**: "Top 10 Teams by Win Rate"
- **X-axis**: Team names
- **Y-axis**: Win rate (%)
- **Color**: Viridis color scale
- **Purpose**: Ranks teams by performance

#### **Chart 4: Home vs Away Win Rate Scatter Plot**
- **Type**: Scatter Plot
- **Data**: Home win rate vs Away win rate
- **Chart Name**: "Home vs Away Win Rate"
- **X-axis**: Home win rate (%)
- **Y-axis**: Away win rate (%)
- **Hover Data**: Team name, Total matches
- **Reference Line**: Diagonal line (y=x)
- **Purpose**: Identifies teams with home/away bias

### **3. Venue Analysis Section Charts**

#### **Chart 5: Top 10 Venues by Match Count**
- **Type**: Bar Chart
- **Data**: Venue names vs Match count
- **Chart Name**: "Top 10 Venues by Match Count"
- **X-axis**: Venue names (rotated 45°)
- **Y-axis**: Total matches
- **Purpose**: Shows most active venues

#### **Chart 6: Home Advantage vs Toss Impact Scatter Plot**
- **Type**: Scatter Plot with Size Encoding
- **Data**: Home advantage rate vs Toss impact rate
- **Chart Name**: "Home Advantage vs Toss Impact by Venue"
- **X-axis**: Home advantage (%)
- **Y-axis**: Toss impact (%)
- **Size**: Total matches (bubble size)
- **Hover Data**: Venue names
- **Purpose**: Identifies venue characteristics

### **4. Season Trends Section Charts**

#### **Chart 7: Matches by Season Line Chart**
- **Type**: Line Chart
- **Data**: Season vs Match count
- **Chart Name**: "Matches Played by Season"
- **X-axis**: Season
- **Y-axis**: Total matches
- **Purpose**: Shows IPL expansion

#### **Chart 8: Home Advantage vs Toss Impact Over Time**
- **Type**: Dual-Axis Line Chart
- **Data**: Season vs Home advantage and Toss impact
- **Chart Name**: "Home Advantage vs Toss Impact Over Time"
- **X-axis**: Season
- **Y-axis (Left)**: Home advantage (%)
- **Y-axis (Right)**: Toss impact (%)
- **Purpose**: Shows trend evolution

#### **Chart 9: Run Rate Trends by Season**
- **Type**: Multi-Line Chart
- **Data**: Season vs Home and Away run rates
- **Chart Name**: "Average Run Rates by Season"
- **X-axis**: Season
- **Y-axis**: Run rate (runs per over)
- **Lines**: Home run rate, Away run rate
- **Purpose**: Shows batting evolution

### **5. Predictive Analytics Section Charts**

#### **Chart 10: Feature Importance Bar Chart**
- **Type**: Bar Chart
- **Data**: Feature names vs Importance scores
- **Chart Name**: "Feature Importance in Match Outcome Prediction"
- **X-axis**: Feature names
- **Y-axis**: Importance score
- **Purpose**: Shows which factors matter most

### **6. Insights Section Charts**

#### **Chart 11: Key Performance Factors**
- **Type**: Bar Chart
- **Data**: Factor names vs Impact percentage
- **Chart Name**: "Impact of Key Performance Factors"
- **X-axis**: Performance factors
- **Y-axis**: Impact (%)
- **Purpose**: Shows relative importance of factors

---

## 📐 Statistical Formulas

### **1. Win Rate Formula**
```
Win Rate = (Wins ÷ Total Matches) × 100
```

### **2. Home Advantage Formula**
```
Home Advantage = Home Win Rate - Away Win Rate
```

### **3. Toss Impact Formula**
```
Toss Impact = (Toss Winner = Match Winner) ÷ Total Matches × 100
```

### **4. Run Rate Formula**
```
Run Rate = Total Runs ÷ Total Overs
```

### **5. Performance Index Formula**
```
Performance Index = (Home Advantage × 0.3) + (Toss Impact × 0.2) + (Run Rate × 0.5)
```

### **6. Accuracy Formula**
```
Accuracy = (True Positives + True Negatives) ÷ Total Predictions × 100
```

### **7. Feature Importance Formula**
```
Feature Importance = Model-specific importance scores (varies by algorithm)
```

---

## 🎯 Performance Indicators

### **1. Team Performance Indicators**
- **Win Rate**: Primary performance metric
- **Home Advantage**: Venue familiarity benefit
- **Toss Win Rate**: Luck factor measurement
- **Consistency Score**: Performance stability

### **2. Venue Performance Indicators**
- **Activity Level**: Total matches hosted
- **Home Advantage Rate**: Venue bias measurement
- **Toss Impact Rate**: Decision influence
- **Performance Score**: Composite venue rating

### **3. Seasonal Performance Indicators**
- **Growth Rate**: Year-over-year match increase
- **Trend Direction**: Performance evolution
- **Volatility**: Performance consistency
- **Peak Performance**: Best season identification

### **4. Predictive Performance Indicators**
- **Model Accuracy**: Prediction correctness
- **Feature Importance**: Factor influence ranking
- **Prediction Confidence**: Model certainty level
- **Error Rate**: Misclassification percentage

---

## 🔍 Data Quality Metrics

### **1. Completeness**
```python
completeness = (Non-null values ÷ Total values) × 100
```

### **2. Consistency**
```python
consistency = (Consistent records ÷ Total records) × 100
```

### **3. Accuracy**
```python
accuracy = (Correct values ÷ Total values) × 100
```

### **4. Validity**
```python
validity = (Valid records ÷ Total records) × 100
```

---

## 📊 Summary Statistics

### **Dataset Overview:**
- **Total Records**: 1,034 matches
- **Seasons Covered**: 2008-2023
- **Teams**: 15+ unique teams
- **Venues**: 50+ unique venues
- **Features**: 40+ columns
- **Data Quality**: 95%+ completeness

### **Key Metrics Calculated:**
- **Team Metrics**: 7 per team
- **Venue Metrics**: 3 per venue
- **Season Metrics**: 5 per season
- **ML Features**: 3 primary features
- **Charts Generated**: 11 interactive visualizations

### **Performance Benchmarks:**
- **Model Accuracy**: 65-75% (typical for sports prediction)
- **Home Advantage**: 55-60% (industry standard)
- **Toss Impact**: 50-55% (random baseline: 50%)
- **Data Processing Time**: <5 seconds
- **Chart Rendering Time**: <2 seconds

---

This comprehensive documentation provides all the mathematical formulas, calculations, and chart specifications used in the IPL Performance Analytics project. Each metric is clearly defined with its purpose, formula, and interpretation guidelines.

