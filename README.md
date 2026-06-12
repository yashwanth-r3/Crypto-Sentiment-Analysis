# Crypto Market Sentiment vs Trader Performance Analysis

## Overview

This project analyzes the relationship between cryptocurrency market sentiment and trader performance using:

* Historical Hyperliquid Trader Data
* Bitcoin Fear & Greed Index

The objective is to investigate whether market sentiment influences trading profitability and activity.

## Datasets

### Historical Trader Data

Contains:

* Account
* Coin
* Execution Price
* Size USD
* Closed PnL
* Fee
* Timestamp
* Trade ID

Records: 211,224

### Fear & Greed Index

Contains:

* Date
* Sentiment Value
* Classification

Records: 2,644

## Methodology

1. Load datasets using Pandas
2. Convert timestamps into daily dates
3. Aggregate trade metrics by date
4. Merge with sentiment data
5. Analyze profitability and activity across sentiment categories
6. Visualize findings using Matplotlib

## Results

Key observations:

* Fear periods showed the highest average profitability.
* Trading activity was highest during Fear conditions.
* Extreme Greed did not necessarily correspond to the highest profits.

## Generated Charts

* `Outputs/pnl_by_sentiment.png` - Average PnL by market sentiment.
* `Outputs/trades_by_sentiment.png` - Average trade count by market sentiment.

To include the generated PNG in markdown, use:

```md
![Average PnL by Market Sentiment](Outputs/pnl_by_sentiment.png)
```

## Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* VS Code

## Running the Project

```bash
pip install -r requirements.txt
python main.py
```

## Author

Yashwanth
