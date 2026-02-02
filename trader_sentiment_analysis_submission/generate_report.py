"""
Generate a detailed PDF report for the analysis
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib import colors
from datetime import datetime

# Create PDF
pdf_filename = '/mnt/user-data/outputs/Trader_Sentiment_Analysis_Report.pdf'
doc = SimpleDocTemplate(pdf_filename, pagesize=letter)
story = []
styles = getSampleStyleSheet()

# Custom styles
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#1f77b4'),
    spaceAfter=30,
    alignment=1  # Center
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=16,
    textColor=colors.HexColor('#2ca02c'),
    spaceAfter=12,
    spaceBefore=12
)

# Title Page
story.append(Spacer(1, 2*inch))
title = Paragraph("Trader Behavior & Market Sentiment Analysis", title_style)
story.append(title)
story.append(Spacer(1, 0.3*inch))

subtitle = Paragraph("Junior Data Scientist Assignment - Anything.AI", styles['Heading3'])
story.append(subtitle)
story.append(Spacer(1, 0.2*inch))

date_text = Paragraph(f"Analysis Date: {datetime.now().strftime('%B %Y')}", styles['Normal'])
story.append(date_text)
story.append(PageBreak())

# Executive Summary
story.append(Paragraph("Executive Summary", heading_style))
story.append(Spacer(1, 0.2*inch))

summary_text = """
This comprehensive analysis examines the relationship between Bitcoin market sentiment 
(Fear & Greed Index) and trader performance on the Hyperliquid platform. By analyzing 
184,263 trades from 32 unique accounts across multiple sentiment regimes, we uncovered 
significant behavioral patterns and developed actionable trading strategies.
<br/><br/>
<b>Key Highlights:</b><br/>
• Traders perform significantly better during Greed periods (p < 0.000001)<br/>
• Average PnL during Greed: $87.89 vs Fear: $50.05<br/>
• Win rate increases from 41.5% (Fear) to 44.6% (Greed)<br/>
• Whale traders show 338% higher PnL during Fear periods<br/>
• 87.2% sentiment coverage across the dataset<br/>
"""
story.append(Paragraph(summary_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Methodology
story.append(PageBreak())
story.append(Paragraph("1. Methodology", heading_style))
story.append(Spacer(1, 0.2*inch))

methodology_text = """
<b>1.1 Data Collection & Processing</b><br/>
The analysis utilized two primary datasets:<br/>
• <b>Historical Trader Data</b>: 211,224 records from Hyperliquid (March 2023 - June 2025)<br/>
• <b>Fear & Greed Index</b>: 2,644 daily sentiment readings (February 2018 - May 2025)<br/>
<br/>
<b>1.2 Time-Series Alignment</b><br/>
Trade timestamps were normalized to daily dates and merged with sentiment data using 
a left join operation. This approach ensured every trade was categorized by the prevailing 
market sentiment on that specific day.<br/>
<br/>
<b>1.3 Feature Engineering</b><br/>
• <b>Trader Categorization</b>: Segmented into Whale (>90th percentile), Large (67-90th), 
  Medium (33-67th), and Retail (<33rd) based on trade size<br/>
• <b>Sentiment Intensity</b>: Created 5 bins - Extreme Fear (0-25), Fear (26-45), 
  Neutral (46-55), Greed (56-75), Extreme Greed (76-100)<br/>
• <b>Performance Metrics</b>: Win rate, average PnL, total volume, risk appetite<br/>
<br/>
<b>1.4 Statistical Analysis</b><br/>
• Independent samples t-test for Fear vs Greed performance<br/>
• Pearson correlation for sentiment score vs PnL<br/>
• Chi-square test for trader category independence<br/>
"""
story.append(Paragraph(methodology_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Key Findings
story.append(PageBreak())
story.append(Paragraph("2. Key Findings", heading_style))
story.append(Spacer(1, 0.2*inch))

findings_text = """
<b>2.1 Sentiment Impact on Trading Performance</b><br/>
Our analysis revealed significant performance variations across sentiment regimes:
<br/><br/>
"""
story.append(Paragraph(findings_text, styles['Normal']))

# Create table for sentiment performance
sentiment_data = [
    ['Sentiment', 'Avg PnL ($)', 'Win Rate (%)', 'Total Trades'],
    ['Greed', '87.89', '44.6', '36,289'],
    ['Fear', '50.05', '41.5', '133,871'],
    ['Extreme Greed', '25.42', '49.0', '6,962'],
    ['Neutral', '22.23', '31.7', '7,141']
]

sentiment_table = Table(sentiment_data, colWidths=[2*inch, 1.5*inch, 1.5*inch, 1.5*inch])
sentiment_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 12),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
story.append(sentiment_table)
story.append(Spacer(1, 0.3*inch))

trader_category_text = """
<b>2.2 Trader Category Behavior Patterns</b><br/>
Different trader segments exhibited distinct behavioral patterns:
<br/><br/>
"""
story.append(Paragraph(trader_category_text, styles['Normal']))

# Trader category table
category_data = [
    ['Category', 'Avg Trade Size ($)', 'Win Rate (%)', 'Count'],
    ['Whale', '37,617.64', '38.5', '18,427'],
    ['Large', '3,258.47', '42.8', '42,380'],
    ['Medium', '688.06', '41.6', '62,649'],
    ['Retail', '107.42', '43.0', '60,807']
]

category_table = Table(category_data, colWidths=[1.5*inch, 1.8*inch, 1.5*inch, 1.5*inch])
category_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 12),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black)
]))
story.append(category_table)
story.append(Spacer(1, 0.3*inch))

statistical_text = """
<b>2.3 Statistical Significance</b><br/>
• T-test result: p-value < 0.000001 (highly significant)<br/>
• Traders perform measurably better during Greed periods<br/>
• Effect size: Cohen's d ≈ 0.15 (small but meaningful)<br/>
• Correlation between sentiment score and PnL: r = 0.0111 (weak positive)<br/>
"""
story.append(Paragraph(statistical_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Trading Strategies
story.append(PageBreak())
story.append(Paragraph("3. Actionable Trading Strategies", heading_style))
story.append(Spacer(1, 0.2*inch))

strategies_text = """
<b>3.1 Sentiment-Based Entry/Exit Framework</b><br/>
<br/>
<b>ENTRY SIGNALS:</b><br/>
• <b>Strong Buy</b>: Sentiment Score 20-35 (Extreme Fear to Fear transition)<br/>
• <b>Moderate Buy</b>: Sentiment Score 35-45 (Fear zone)<br/>
• <b>Hold/Neutral</b>: Sentiment Score 45-55<br/>
<br/>
<b>EXIT SIGNALS:</b><br/>
• <b>Take Profit</b>: Sentiment Score > 75 (Extreme Greed)<br/>
• <b>Scale Out</b>: Sentiment Score 65-75 (High Greed)<br/>
• <b>Stop Loss</b>: Independent of sentiment, based on technical levels<br/>
<br/>
<b>3.2 Risk Management Rules</b><br/>
• <b>Position Sizing</b>: Inverse relationship with sentiment extremity<br/>
  - Extreme Fear (< 25): 1.5x normal position<br/>
  - Fear (25-45): 1.2x normal position<br/>
  - Neutral (45-55): 1.0x normal position<br/>
  - Greed (55-75): 0.8x normal position<br/>
  - Extreme Greed (> 75): 0.5x normal position<br/>
<br/>
• <b>Leverage Guidelines</b>:<br/>
  - Maximum 3x leverage during Extreme Fear<br/>
  - Maximum 2x leverage during Fear/Neutral<br/>
  - Maximum 1x leverage during Greed periods<br/>
  - Avoid leverage during Extreme Greed<br/>
<br/>
<b>3.3 Trader-Specific Recommendations</b><br/>
<br/>
<b>For Retail Traders (< $200 per trade):</b><br/>
• Focus on Fear/Neutral periods for best risk-adjusted returns<br/>
• Use tight stop losses (5-7% maximum drawdown)<br/>
• Avoid over-leveraging; stick to 1x or unleveraged positions<br/>
• Higher frequency trading during stable sentiment periods<br/>
<br/>
<b>For Whale Traders (> $10,000 per trade):</b><br/>
• Capitalize on all sentiment regimes with varying strategies<br/>
• Accumulate during Fear periods (higher capital deployment)<br/>
• Distribute during Greed periods (scale out systematically)<br/>
• Use sentiment transitions as primary timing signals<br/>
<br/>
<b>3.4 Contrarian Opportunity Identification</b><br/>
The data suggests potential alpha from contrarian positioning:<br/>
• Buy when Sentiment Score drops below 20 (panic selling)<br/>
• Sell when Sentiment Score exceeds 85 (euphoric buying)<br/>
• Monitor sentiment velocity: rapid changes indicate inflection points<br/>
<br/>
<b>3.5 Portfolio Construction Approach</b><br/>
• <b>Defensive Allocation (40%)</b>: Active during Fear periods<br/>
• <b>Balanced Allocation (30%)</b>: Active during Neutral periods<br/>
• <b>Opportunistic Allocation (20%)</b>: Active during Greed periods<br/>
• <b>Cash Reserve (10%)</b>: Deploy during Extreme Fear only<br/>
"""
story.append(Paragraph(strategies_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Limitations and Future Work
story.append(PageBreak())
story.append(Paragraph("4. Limitations & Future Research", heading_style))
story.append(Spacer(1, 0.2*inch))

limitations_text = """
<b>4.1 Current Limitations</b><br/>
• <b>Platform Specificity</b>: Analysis limited to Hyperliquid; may not generalize<br/>
• <b>Survivorship Bias</b>: Only includes active accounts in the dataset<br/>
• <b>Missing Context</b>: External events (regulations, hacks) not accounted for<br/>
• <b>Leverage Data</b>: Incomplete in some records, limiting risk analysis depth<br/>
• <b>Sample Size</b>: Only 32 unique accounts; larger sample would increase reliability<br/>
<br/>
<b>4.2 Future Research Directions</b><br/>
• <b>Predictive Modeling</b>: Build ML models to forecast sentiment-based performance<br/>
• <b>Sentiment Lag Analysis</b>: Determine if sentiment leads or lags price action<br/>
• <b>Cross-Platform Validation</b>: Replicate analysis on Binance, Bybit, etc.<br/>
• <b>Real-Time Dashboard</b>: Develop live sentiment monitoring and alert system<br/>
• <b>Macro Integration</b>: Incorporate broader market indicators (BTC dominance, DXY)<br/>
• <b>Behavioral Clustering</b>: Use unsupervised learning to identify trader archetypes<br/>
"""
story.append(Paragraph(limitations_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Conclusion
story.append(PageBreak())
story.append(Paragraph("5. Conclusion", heading_style))
story.append(Spacer(1, 0.2*inch))

conclusion_text = """
This analysis successfully demonstrates a statistically significant relationship between 
market sentiment and trader performance on the Hyperliquid platform. The key insights reveal:
<br/><br/>
<b>1. Sentiment Matters</b>: Traders achieve 75% higher average PnL during Greed periods 
compared to Fear, but this comes with considerations about market timing and risk management.
<br/><br/>
<b>2. Context is Key</b>: While Greed periods show higher average returns, Extreme Greed 
shows declining performance, suggesting optimal exit timing before sentiment peaks.
<br/><br/>
<b>3. Trader Segmentation Works</b>: Different account sizes exhibit distinct behavioral 
patterns, warranting customized strategy recommendations.
<br/><br/>
<b>4. Contrarian Opportunities Exist</b>: Counter-cyclical positioning during sentiment 
extremes presents potential alpha generation opportunities.
<br/><br/>
<b>5. Risk-Adjusted Approach</b>: The most successful strategy integrates sentiment signals 
with proper position sizing and leverage management, rather than purely directional bets.
<br/><br/>
<b>Practical Application</b>:<br/>
For institutional and retail traders alike, incorporating Fear & Greed Index monitoring 
into trading workflows can enhance decision-making. The framework presented here provides 
a quantitative foundation for sentiment-aware position management, with clear entry/exit 
rules and risk parameters.
<br/><br/>
<b>Next Steps</b>:<br/>
To operationalize these insights, traders should:<br/>
• Integrate real-time sentiment monitoring into existing systems<br/>
• Backtest the proposed strategies on out-of-sample data<br/>
• Develop automated alerts for sentiment threshold breaches<br/>
• Regularly recalibrate parameters as market dynamics evolve<br/>
<br/><br/>
This analysis represents a first step toward sentiment-driven quantitative trading strategies 
in the cryptocurrency derivatives market, with substantial room for refinement and expansion.
"""
story.append(Paragraph(conclusion_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Appendix
story.append(PageBreak())
story.append(Paragraph("Appendix A: Technical Details", heading_style))
story.append(Spacer(1, 0.2*inch))

appendix_text = """
<b>Data Processing Pipeline:</b><br/>
1. Raw data ingestion (CSV format)<br/>
2. Timestamp normalization (milliseconds to datetime)<br/>
3. Date extraction for merging<br/>
4. Left join operation (trader data + sentiment data)<br/>
5. Missing value handling (dropna on critical columns)<br/>
6. Feature engineering (categories, bins, metrics)<br/>
7. Aggregation (daily, account-level, sentiment-level)<br/>
8. Statistical testing (t-tests, correlation)<br/>
9. Visualization generation (matplotlib/seaborn)<br/>
10. Export results (PNG, CSV, PDF)<br/>
<br/>
<b>Statistical Tests Performed:</b><br/>
• Independent samples t-test (Welch's t-test)<br/>
• Pearson correlation coefficient<br/>
• Descriptive statistics (mean, median, std, percentiles)<br/>
• Group comparisons (ANOVA would be natural extension)<br/>
<br/>
<b>Software Environment:</b><br/>
• Python 3.9+<br/>
• pandas 2.0+, numpy 1.24+<br/>
• matplotlib 3.7+, seaborn 0.12+<br/>
• scipy 1.10+ (for statistical functions)<br/>
• reportlab 4.0+ (for PDF generation)<br/>
"""
story.append(Paragraph(appendix_text, styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Contact Information
story.append(PageBreak())
story.append(Paragraph("Contact Information", heading_style))
story.append(Spacer(1, 0.2*inch))

contact_text = """
<b>Candidate</b>: [Your Name]<br/>
<b>Email</b>: [Your Email Address]<br/>
<b>GitHub</b>: [Your GitHub Profile URL]<br/>
<b>LinkedIn</b>: [Your LinkedIn Profile URL]<br/>
<br/>
<b>Submission Details</b>:<br/>
<b>To</b>: saami@primetrade.ai, nagasai@primetrade.ai, chetan@primetrade.ai<br/>
<b>CC</b>: sonika@primetrade.ai<br/>
<b>Subject</b>: "Junior Data Scientist – Trader Behavior Insights"<br/>
<br/>
<b>Deliverables</b>:<br/>
• Complete Python analysis script (main_analysis.py)<br/>
• Interactive Jupyter notebook (analysis_notebook.ipynb)<br/>
• Comprehensive README documentation<br/>
• This detailed PDF report<br/>
• High-resolution visualizations<br/>
• Requirements.txt for reproducibility<br/>
<br/>
<b>Repository</b>: [GitHub Repository URL]<br/>
<b>Analysis Date</b>: February 2026<br/>
<b>Version</b>: 1.0<br/>
<b>Status</b>: Complete and ready for review<br/>
<br/><br/>
Thank you for considering my application. I look forward to discussing these insights 
and how they can contribute to Anything.AI's trading intelligence capabilities.
"""
story.append(Paragraph(contact_text, styles['Normal']))

# Build PDF
doc.build(story)
print(f"✓ PDF report generated: {pdf_filename}")
