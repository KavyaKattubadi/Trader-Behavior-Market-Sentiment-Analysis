# Trader Behavior & Market Sentiment Analysis

**Junior Data Scientist Assignment - Anything.AI**

## 📋 Project Overview

This project analyzes the relationship between Bitcoin Market Sentiment (Fear & Greed Index) and Historical Trader Performance data from Hyperliquid to uncover hidden patterns and deliver insights for smarter trading strategies.

## 🎯 Objectives

1. Explore correlations between trader performance and market sentiment
2. Identify behavioral patterns across different sentiment regimes
3. Develop actionable trading strategies based on data-driven insights
4. Segment traders by performance and identify contrarian opportunities

## 📊 Datasets

### 1. Bitcoin Market Sentiment Dataset
- **Source**: Fear & Greed Index historical data
- **Size**: 2,644 records
- **Date Range**: 2018-02-01 to 2025-05-02
- **Columns**: timestamp, value (0-100), classification (Fear/Greed), date

### 2. Historical Trader Data from Hyperliquid
- **Size**: 211,224 records
- **Date Range**: 2023-03-28 to 2025-06-15
- **Key Columns**: 
  - Account (trader identifier)
  - Execution Price, Size (USD), Side (Buy/Sell)
  - Closed PnL, Leverage, Timestamp
  - Start Position, Direction

## 🛠️ Technical Stack

- **Python 3.9+**
- **Libraries**:
  - `pandas` - Data manipulation and time-series alignment
  - `numpy` - Numerical computations and vectorized operations
  - `matplotlib` & `seaborn` - Data visualization
  - `scipy.stats` - Statistical analysis and hypothesis testing

## 📁 Project Structure

```
trader-sentiment-analysis/
│
├── README.md                          # This file
├── main_analysis.py                   # Main analysis script
├── analysis_notebook.ipynb            # Interactive Jupyter notebook
├── requirements.txt                   # Python dependencies
│
├── data/
│   ├── historical_trader_data.csv     # Raw trader data
│   └── fear_greed_index.csv           # Raw sentiment data
│
└── outputs/
    ├── sentiment_analysis_visualizations.png  # Main visualizations
    ├── detailed_report.pdf                    # Comprehensive report
    └── summary_statistics.csv                 # Key metrics export
```

## 🚀 Getting Started

### Installation

```bash
# Clone repository
git clone <repository-url>
cd trader-sentiment-analysis

# Install dependencies
pip install -r requirements.txt

# Run analysis
python main_analysis.py
```

### Quick Start with Jupyter Notebook

```bash
jupyter notebook analysis_notebook.ipynb
```

## 🔬 Methodology

### Step 1: Time-Series Alignment
- Normalized trade timestamps to daily dates
- Performed left join of Trader Data onto Sentiment Data
- Achieved 87.2% sentiment coverage across 184,263 trades

### Step 2: Feature Engineering
Created performance metrics:
- **Trader Categories**: Whale, Large, Medium, Retail (based on trade size percentiles)
- **Sentiment Intensity**: Extreme Fear (0-25), Fear (26-45), Neutral (46-55), Greed (56-75), Extreme Greed (76-100)
- **Win Rate**: Ratio of profitable trades
- **Risk Metrics**: Average leverage, position sizing

### Step 3: Statistical Analysis
- **Hypothesis Testing**: T-test comparing Fear vs Greed performance
  - Result: SIGNIFICANT difference (p < 0.000001)
  - Mean PnL (Greed): $87.89 > Mean PnL (Fear): $50.05
- **Correlation Analysis**: Fear/Greed Score vs Closed PnL
  - Pearson r = 0.0111 (weak positive correlation)

### Step 4: Pattern Recognition
- Segmented traders into cohorts (Whale vs Retail)
- Identified contrarian trading opportunities
- Analyzed leverage usage across sentiment phases

## 📈 Key Findings

### 1. Sentiment Impact on Performance
- **Greed** periods show highest average PnL: $87.89
- **Fear** periods show moderate PnL: $50.05
- **Extreme Greed** shows lower PnL: $25.42 (potential overextension)
- **Neutral** periods show lowest PnL: $22.23

### 2. Trader Behavior by Category
- **Whales** (>90th percentile): 
  - Average trade size: $37,617.64
  - Win rate: 38.54%
  - Highest PnL in all sentiment regimes
  
- **Retail** (<33rd percentile):
  - Average trade size: $107.42
  - Win rate: 42.98%
  - Best performance with tight risk management

### 3. Statistical Significance
- Traders perform **significantly better** during Greed periods vs Fear
- Win rate increases from 41.5% (Fear) to 44.6% (Greed)
- 49% win rate during Extreme Greed (but lower average PnL)

## 💡 Actionable Trading Strategies

### 1. Contrarian Strategy
```
IF Sentiment Score < 25 (Extreme Fear):
    → INCREASE position sizes (buy opportunity)
    → Historical data shows fear creates entry points
    
IF Sentiment Score > 75 (Extreme Greed):
    → REDUCE positions or take profits
    → Higher win rate but diminishing returns
```

### 2. Risk Management Framework
- **Low Risk**: Sentiment 40-60 (Neutral zone)
- **Medium Risk**: Sentiment 25-40 or 60-75
- **High Risk**: Sentiment < 25 or > 75
- Adjust position sizing inversely to sentiment extremity

### 3. Trader-Specific Recommendations

**For Retail Traders**:
- Focus on Fear/Neutral periods (better risk/reward)
- Use tighter stop losses (higher variance)
- Avoid over-leveraging during Extreme Greed

**For Whale Traders**:
- Capitalize on all sentiment regimes
- Larger positions during Fear periods
- Scale out during Extreme Greed

### 4. Timing Optimization
- **Best Entry**: During Fear → Neutral transitions
- **Best Exit**: During Greed → Neutral transitions
- **Avoid**: Sustained Extreme Greed (> 80 score)

## 📊 Visualizations

The analysis generates 6 comprehensive visualizations:

1. **PnL Distribution by Sentiment** - Boxplot showing profit variance
2. **Win Rate by Sentiment** - Bar chart of success rates
3. **Trade Size Analysis** - Category and sentiment breakdown
4. **Cumulative PnL Over Time** - Time-series performance tracking
5. **Activity Heatmap** - Trading volume by category and sentiment
6. **Scatter Plot** - Fear/Greed score vs PnL relationship

## 🔍 Data Quality & Limitations

### Data Coverage
- **87.2%** of trades have sentiment data
- **32** unique trader accounts analyzed
- **184,263** trades with complete data

### Limitations
1. Survivorship bias: Only includes active accounts in dataset
2. Limited to Hyperliquid platform (may not generalize)
3. Does not account for external market events
4. Leverage data incomplete in some records

### Future Improvements
1. Include broader market data (BTC price, volume)
2. Sentiment lag analysis (does sentiment predict or follow?)
3. Machine learning models for prediction
4. Real-time sentiment monitoring dashboard

## 📄 Files Included

1. **main_analysis.py** - Complete Python analysis script
2. **analysis_notebook.ipynb** - Interactive Jupyter notebook
3. **README.md** - This comprehensive documentation
4. **requirements.txt** - Python package dependencies
5. **outputs/** - Generated visualizations and reports

## 📞 Contact Information

**Candidate**: Kavya Kattubadi
**Email**: kavyakattubadi03@gmail.com
**GitHub**: https://github.com/KavyaKattubadi
**LinkedIn**: https://www.linkedin.com/in/kavya-kattubadi-620635291/

**Submission**:
- To: saami@primetrade.ai, nagasai@primetrade.ai, chetan@primetrade.ai
- CC: sonika@primetrade.ai
- Subject: "Junior Data Scientist – Trader Behavior Insights"

## 📝 License

This project is submitted as part of the Anything.AI Junior Data Scientist hiring process.

---

**Analysis Date**: February 2026
**Version**: 1.0
**Status**: ✅ Complete
