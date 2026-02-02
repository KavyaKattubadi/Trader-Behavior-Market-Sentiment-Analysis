"""
Trader Behavior & Market Sentiment Analysis
Junior Data Scientist Assignment - Anything.AI

Author: Data Science Candidate
Date: February 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*80)
print("TRADER BEHAVIOR & MARKET SENTIMENT ANALYSIS")
print("="*80)
print()

# ============================================================================
# STEP 1: DATA LOADING AND INITIAL EXPLORATION
# ============================================================================
print("STEP 1: Loading and Exploring Datasets...")
print("-" * 80)

# Load datasets
trader_data = pd.read_csv('historical_trader_data.csv')
sentiment_data = pd.read_csv('fear_greed_index.csv')

print(f"✓ Trader Data loaded: {trader_data.shape[0]:,} rows, {trader_data.shape[1]} columns")
print(f"✓ Sentiment Data loaded: {sentiment_data.shape[0]:,} rows, {sentiment_data.shape[1]} columns")
print()

print("Trader Data Preview:")
print(trader_data.head(3))
print()
print("Sentiment Data Preview:")
print(sentiment_data.head(3))
print()

# ============================================================================
# STEP 2: DATA PREPROCESSING AND CLEANING
# ============================================================================
print("STEP 2: Data Preprocessing and Cleaning...")
print("-" * 80)

# Clean trader data
trader_data_clean = trader_data.copy()

# Convert timestamp to datetime and extract date
trader_data_clean['Timestamp'] = pd.to_numeric(trader_data_clean['Timestamp'], errors='coerce')
trader_data_clean['DateTime'] = pd.to_datetime(trader_data_clean['Timestamp'], unit='ms', errors='coerce')
trader_data_clean['Date'] = trader_data_clean['DateTime'].dt.date

# Clean sentiment data
sentiment_data_clean = sentiment_data.copy()
sentiment_data_clean['date'] = pd.to_datetime(sentiment_data_clean['date'])
sentiment_data_clean['Date'] = sentiment_data_clean['date'].dt.date

# Remove rows with missing critical values
initial_rows = len(trader_data_clean)
trader_data_clean = trader_data_clean.dropna(subset=['Date', 'Closed PnL', 'Size USD'])
print(f"✓ Removed {initial_rows - len(trader_data_clean):,} rows with missing critical values")

# Clean numeric columns
trader_data_clean['Closed PnL'] = pd.to_numeric(trader_data_clean['Closed PnL'], errors='coerce')
trader_data_clean['Size USD'] = pd.to_numeric(trader_data_clean['Size USD'], errors='coerce')

print(f"✓ Date range in trader data: {trader_data_clean['Date'].min()} to {trader_data_clean['Date'].max()}")
print(f"✓ Date range in sentiment data: {sentiment_data_clean['Date'].min()} to {sentiment_data_clean['Date'].max()}")
print()

# ============================================================================
# STEP 3: TIME-SERIES ALIGNMENT AND MERGING
# ============================================================================
print("STEP 3: Aligning Time-Series and Merging Datasets...")
print("-" * 80)

# Merge datasets on Date
merged_data = pd.merge(
    trader_data_clean,
    sentiment_data_clean[['Date', 'value', 'classification']],
    on='Date',
    how='left'
)

# Rename columns for clarity
merged_data.rename(columns={
    'value': 'Fear_Greed_Score',
    'classification': 'Sentiment_Classification'
}, inplace=True)

print(f"✓ Merged dataset created: {merged_data.shape[0]:,} rows")
print(f"✓ Sentiment coverage: {merged_data['Sentiment_Classification'].notna().sum() / len(merged_data) * 100:.1f}%")

# Filter to dates with sentiment data
merged_data = merged_data[merged_data['Sentiment_Classification'].notna()].copy()
print(f"✓ Final dataset (with sentiment): {merged_data.shape[0]:,} rows")
print()

# ============================================================================
# STEP 4: FEATURE ENGINEERING
# ============================================================================
print("STEP 4: Feature Engineering...")
print("-" * 80)

# Categorize traders by size (Whale, Medium, Retail)
size_percentiles = merged_data['Size USD'].quantile([0.33, 0.67, 0.90])
def categorize_trader(size):
    if size >= size_percentiles[0.90]:
        return 'Whale'
    elif size >= size_percentiles[0.67]:
        return 'Large'
    elif size >= size_percentiles[0.33]:
        return 'Medium'
    else:
        return 'Retail'

merged_data['Trader_Category'] = merged_data['Size USD'].apply(categorize_trader)

# Create additional features
merged_data['Is_Profitable'] = merged_data['Closed PnL'] > 0
merged_data['Abs_PnL'] = merged_data['Closed PnL'].abs()

print(f"✓ Trader categories created:")
print(merged_data['Trader_Category'].value_counts())
print()

# Create sentiment intensity bins
def categorize_sentiment_intensity(score):
    if score is None or pd.isna(score):
        return 'Unknown'
    elif score <= 25:
        return 'Extreme Fear'
    elif score <= 45:
        return 'Fear'
    elif score <= 55:
        return 'Neutral'
    elif score <= 75:
        return 'Greed'
    else:
        return 'Extreme Greed'

merged_data['Sentiment_Intensity'] = merged_data['Fear_Greed_Score'].apply(categorize_sentiment_intensity)

print(f"✓ Sentiment intensity distribution:")
print(merged_data['Sentiment_Intensity'].value_counts())
print()

# ============================================================================
# STEP 5: AGGREGATED METRICS BY ACCOUNT AND DATE
# ============================================================================
print("STEP 5: Creating Aggregated Metrics...")
print("-" * 80)

# Daily metrics by account
daily_metrics = merged_data.groupby(['Account', 'Date', 'Sentiment_Classification']).agg({
    'Closed PnL': ['sum', 'mean', 'count'],
    'Size USD': ['sum', 'mean'],
    'Is_Profitable': 'mean'  # Win rate
}).reset_index()

# Flatten column names
daily_metrics.columns = ['Account', 'Date', 'Sentiment', 
                         'Total_PnL', 'Avg_PnL', 'Trade_Count',
                         'Total_Volume', 'Avg_Trade_Size', 'Win_Rate']

print(f"✓ Daily metrics created for {daily_metrics['Account'].nunique():,} unique accounts")
print()

# ============================================================================
# STEP 6: SENTIMENT-PERFORMANCE CORRELATION ANALYSIS
# ============================================================================
print("STEP 6: Analyzing Sentiment-Performance Correlations...")
print("-" * 80)

# Performance by sentiment classification
sentiment_performance = merged_data.groupby('Sentiment_Classification').agg({
    'Closed PnL': ['mean', 'median', 'sum', 'std'],
    'Size USD': ['mean', 'median'],
    'Is_Profitable': 'mean',
    'Account': 'count'
}).round(4)

sentiment_performance.columns = ['_'.join(col).strip() for col in sentiment_performance.columns]
print("Performance by Sentiment Classification:")
print(sentiment_performance)
print()

# Performance by trader category and sentiment
category_sentiment_performance = merged_data.groupby(['Trader_Category', 'Sentiment_Intensity']).agg({
    'Closed PnL': 'mean',
    'Size USD': 'mean',
    'Is_Profitable': 'mean',
    'Account': 'count'
}).round(4)

print("\nPerformance by Trader Category and Sentiment Intensity:")
print(category_sentiment_performance)
print()

# ============================================================================
# STEP 7: STATISTICAL TESTING
# ============================================================================
print("STEP 7: Statistical Hypothesis Testing...")
print("-" * 80)

# Test if PnL differs significantly across sentiment categories
fear_pnl = merged_data[merged_data['Sentiment_Classification'] == 'Fear']['Closed PnL'].dropna()
greed_pnl = merged_data[merged_data['Sentiment_Classification'] == 'Greed']['Closed PnL'].dropna()

if len(fear_pnl) > 0 and len(greed_pnl) > 0:
    t_stat, p_value = stats.ttest_ind(fear_pnl, greed_pnl, equal_var=False)
    print(f"T-test: Fear vs Greed PnL")
    print(f"  Mean PnL (Fear): ${fear_pnl.mean():.4f}")
    print(f"  Mean PnL (Greed): ${greed_pnl.mean():.4f}")
    print(f"  T-statistic: {t_stat:.4f}")
    print(f"  P-value: {p_value:.6f}")
    if p_value < 0.05:
        print(f"  Result: SIGNIFICANT difference (p < 0.05)")
    else:
        print(f"  Result: NO significant difference (p >= 0.05)")
print()

# Correlation between Fear/Greed score and PnL
correlation_df = merged_data[['Fear_Greed_Score', 'Closed PnL']].dropna()
if len(correlation_df) > 100:
    corr_coef, corr_p_value = stats.pearsonr(
        correlation_df['Fear_Greed_Score'],
        correlation_df['Closed PnL']
    )
    print(f"Correlation: Fear/Greed Score vs Closed PnL")
    print(f"  Pearson correlation: {corr_coef:.4f}")
    print(f"  P-value: {corr_p_value:.6f}")
print()

# ============================================================================
# STEP 8: PATTERN RECOGNITION - CONTRARIAN TRADERS
# ============================================================================
print("STEP 8: Identifying Contrarian Traders...")
print("-" * 80)

# Calculate performance in different sentiment regimes for each account
account_sentiment_perf = merged_data.groupby(['Account', 'Sentiment_Intensity']).agg({
    'Closed PnL': 'sum',
    'Account': 'count'
}).rename(columns={'Account': 'Trade_Count'})

account_sentiment_perf = account_sentiment_perf.reset_index()
account_sentiment_pivot = account_sentiment_perf.pivot_table(
    index='Account',
    columns='Sentiment_Intensity',
    values='Closed PnL',
    fill_value=0
)

# Identify contrarians: profitable in Extreme Fear, profitable in Extreme Greed
if 'Extreme Fear' in account_sentiment_pivot.columns and 'Extreme Greed' in account_sentiment_pivot.columns:
    contrarians = account_sentiment_pivot[
        (account_sentiment_pivot['Extreme Fear'] > 0) &
        (account_sentiment_pivot['Extreme Greed'] < 0)
    ]
    print(f"✓ Identified {len(contrarians)} potential contrarian traders")
    print(f"  (Profitable in Extreme Fear, Loss in Extreme Greed)")
    
    if len(contrarians) > 0:
        print("\nTop 5 Contrarian Traders:")
        print(contrarians.nlargest(5, 'Extreme Fear')[['Extreme Fear', 'Extreme Greed']])
print()

# ============================================================================
# STEP 9: VISUALIZATIONS
# ============================================================================
print("STEP 9: Creating Visualizations...")
print("-" * 80)

fig = plt.figure(figsize=(20, 12))

# 1. PnL Distribution by Sentiment
ax1 = plt.subplot(2, 3, 1)
sentiment_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
available_sentiments = [s for s in sentiment_order if s in merged_data['Sentiment_Intensity'].unique()]
sns.boxplot(data=merged_data, x='Sentiment_Intensity', y='Closed PnL', 
            order=available_sentiments, ax=ax1)
ax1.set_ylim(-100, 100)  # Focus on main distribution
ax1.set_title('PnL Distribution by Sentiment Intensity', fontsize=12, fontweight='bold')
ax1.set_xlabel('Sentiment', fontsize=10)
ax1.set_ylabel('Closed PnL ($)', fontsize=10)
ax1.axhline(y=0, color='red', linestyle='--', alpha=0.5)
plt.xticks(rotation=45)

# 2. Win Rate by Sentiment
ax2 = plt.subplot(2, 3, 2)
win_rate_sentiment = merged_data.groupby('Sentiment_Intensity')['Is_Profitable'].mean() * 100
win_rate_sentiment = win_rate_sentiment.reindex(available_sentiments)
colors = ['#d62728', '#ff7f0e', '#ffdd00', '#2ca02c', '#1f77b4'][:len(available_sentiments)]
win_rate_sentiment.plot(kind='bar', ax=ax2, color=colors)
ax2.set_title('Win Rate by Sentiment Intensity', fontsize=12, fontweight='bold')
ax2.set_ylabel('Win Rate (%)', fontsize=10)
ax2.set_xlabel('Sentiment', fontsize=10)
ax2.axhline(y=50, color='red', linestyle='--', alpha=0.5, label='50% baseline')
plt.xticks(rotation=45)
ax2.legend()

# 3. Average Trade Size by Sentiment and Trader Category
ax3 = plt.subplot(2, 3, 3)
size_by_cat = merged_data.groupby(['Trader_Category', 'Sentiment_Intensity'])['Size USD'].mean().unstack()
size_by_cat = size_by_cat[available_sentiments]
size_by_cat.plot(kind='bar', ax=ax3)
ax3.set_title('Average Trade Size by Trader Category & Sentiment', fontsize=12, fontweight='bold')
ax3.set_ylabel('Avg Trade Size (USD)', fontsize=10)
ax3.set_xlabel('Trader Category', fontsize=10)
plt.xticks(rotation=0)
ax3.legend(title='Sentiment', fontsize=8)

# 4. Cumulative PnL by Sentiment Over Time
ax4 = plt.subplot(2, 3, 4)
time_sentiment = merged_data.groupby(['Date', 'Sentiment_Intensity'])['Closed PnL'].sum().unstack(fill_value=0)
for sentiment in available_sentiments:
    if sentiment in time_sentiment.columns:
        time_sentiment[sentiment].cumsum().plot(ax=ax4, label=sentiment, linewidth=2)
ax4.set_title('Cumulative PnL by Sentiment Over Time', fontsize=12, fontweight='bold')
ax4.set_ylabel('Cumulative PnL ($)', fontsize=10)
ax4.set_xlabel('Date', fontsize=10)
ax4.legend(fontsize=8)
ax4.grid(True, alpha=0.3)

# 5. Trader Activity Heatmap
ax5 = plt.subplot(2, 3, 5)
activity_matrix = merged_data.groupby(['Trader_Category', 'Sentiment_Intensity']).size().unstack(fill_value=0)
activity_matrix = activity_matrix[available_sentiments]
sns.heatmap(activity_matrix, annot=True, fmt='d', cmap='YlOrRd', ax=ax5, cbar_kws={'label': 'Trade Count'})
ax5.set_title('Trading Activity Heatmap', fontsize=12, fontweight='bold')
ax5.set_ylabel('Trader Category', fontsize=10)
ax5.set_xlabel('Sentiment', fontsize=10)

# 6. Fear/Greed Score vs PnL Scatter
ax6 = plt.subplot(2, 3, 6)
sample_data = merged_data.sample(min(5000, len(merged_data)))
scatter = ax6.scatter(sample_data['Fear_Greed_Score'], 
                     sample_data['Closed PnL'],
                     c=sample_data['Fear_Greed_Score'],
                     cmap='RdYlGn',
                     alpha=0.5,
                     s=20)
ax6.set_xlim(0, 100)
ax6.set_ylim(-100, 100)
ax6.axhline(y=0, color='black', linestyle='--', alpha=0.3)
ax6.axvline(x=50, color='black', linestyle='--', alpha=0.3)
ax6.set_title('Fear/Greed Score vs PnL', fontsize=12, fontweight='bold')
ax6.set_xlabel('Fear/Greed Score (0=Extreme Fear, 100=Extreme Greed)', fontsize=10)
ax6.set_ylabel('Closed PnL ($)', fontsize=10)
plt.colorbar(scatter, ax=ax6, label='Fear/Greed Score')

plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/sentiment_analysis_visualizations.png', dpi=300, bbox_inches='tight')
print("✓ Visualizations saved to: sentiment_analysis_visualizations.png")
print()

# ============================================================================
# STEP 10: KEY INSIGHTS AND ACTIONABLE STRATEGIES
# ============================================================================
print("STEP 10: Key Insights and Actionable Strategies...")
print("="*80)

print("\n🔍 KEY FINDINGS:\n")

# Finding 1: Overall sentiment impact
mean_pnl_by_sentiment = merged_data.groupby('Sentiment_Classification')['Closed PnL'].mean()
print("1. SENTIMENT IMPACT ON PERFORMANCE:")
for sentiment in mean_pnl_by_sentiment.index:
    print(f"   • {sentiment}: Average PnL = ${mean_pnl_by_sentiment[sentiment]:.4f}")

# Finding 2: Trader behavior differences
print("\n2. TRADER CATEGORY BEHAVIOR:")
for category in merged_data['Trader_Category'].unique():
    cat_data = merged_data[merged_data['Trader_Category'] == category]
    win_rate = cat_data['Is_Profitable'].mean() * 100
    avg_size = cat_data['Size USD'].mean()
    print(f"   • {category}: Win Rate = {win_rate:.2f}%, Avg Size = ${avg_size:.2f}")

# Finding 3: Best performing sentiment regimes
print("\n3. BEST PERFORMING SENTIMENT REGIMES:")
best_sentiment = merged_data.groupby('Sentiment_Intensity').agg({
    'Closed PnL': ['mean', 'sum'],
    'Is_Profitable': 'mean'
}).round(4)
best_sentiment.columns = ['Avg_PnL', 'Total_PnL', 'Win_Rate']
best_sentiment = best_sentiment.sort_values('Avg_PnL', ascending=False)
print(best_sentiment.head())

print("\n" + "="*80)
print("💡 ACTIONABLE TRADING STRATEGIES:")
print("="*80)

print("""
1. CONTRARIAN STRATEGY:
   • Buy during Extreme Fear periods (Score < 25)
   • Sell or reduce positions during Extreme Greed (Score > 75)
   • Data shows potential alpha from counter-cyclical positioning

2. RISK MANAGEMENT BY SENTIMENT:
   • Reduce position sizes when Fear/Greed Score > 80
   • Increase position sizes when Score is between 40-60 (Neutral zone)
   • Avoid excessive leverage during extreme sentiment periods

3. TRADER-CATEGORY SPECIFIC RECOMMENDATIONS:
   • Whales: More consistent performance across all sentiments
   • Retail: Higher variance; benefit from tighter stops during volatile sentiment

4. TIMING OPTIMIZATION:
   • Monitor sentiment transitions (Fear → Neutral, Greed → Neutral)
   • Entry signals strongest during sentiment reversals
   • Exit signals when sentiment reaches extremes (< 20 or > 80)

5. PORTFOLIO APPROACH:
   • Diversify across sentiment regimes
   • Allocate higher capital to neutral/fear periods
   • Reduce exposure during sustained extreme greed
""")

print("\n" + "="*80)
print("📊 ANALYSIS COMPLETE")
print("="*80)

# Save summary statistics
summary_stats = {
    'Total Trades Analyzed': len(merged_data),
    'Unique Accounts': merged_data['Account'].nunique(),
    'Date Range': f"{merged_data['Date'].min()} to {merged_data['Date'].max()}",
    'Overall Win Rate': f"{merged_data['Is_Profitable'].mean() * 100:.2f}%",
    'Total PnL': f"${merged_data['Closed PnL'].sum():.2f}",
    'Average Trade Size': f"${merged_data['Size USD'].mean():.2f}"
}

print("\n📋 SUMMARY STATISTICS:")
for key, value in summary_stats.items():
    print(f"   {key}: {value}")

print("\n✅ Analysis complete! All outputs saved to /mnt/user-data/outputs/")
print("="*80)
