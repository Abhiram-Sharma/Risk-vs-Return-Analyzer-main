# Risk vs Return Analyzer

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> A Python tool for visualizing the risk-return profile of multiple stocks.

This application fetches historical stock data, calculates the risk (volatility) and return for each stock, and plots them on a scatter graph for easy comparison.

## Table of Contents

- [Understanding Risk and Return](#understanding-risk-and-return)
- [How to Interpret the Graph](#how-to-interpret-the-graph)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## Understanding Risk and Return

-   **Return**: The gain or loss of a stock over a period, usually expressed as a percentage. In this tool, it's the average of daily returns.
-   **Risk**: The variability of returns, measured by volatility (the standard deviation of daily returns).

The calculations are as follows:

-   **Daily Returns**: The percentage change in price from one day to the next.
-   **Average Return**: The mean of the daily returns over the specified period.
-   **Volatility**: The standard deviation of the daily returns.

## How to Interpret the Graph

Each point on the scatter plot represents a single stock:

-   **X-axis**: Risk (Volatility)
-   **Y-axis**: Return (Average Daily Return)

The ideal position on the graph is the **upper-left corner**, which represents high returns with low risk. Conversely, the **lower-right corner** represents low returns with high risk.

## Tech Stack

-   Python
-   yfinance
-   pandas
-   numpy
-   matplotlib

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/AbhiramSharma/Risk-vs-Return-Analyzer.git
    cd Risk-vs-Return-Analyzer
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Run the analyzer from your terminal:
    ```bash
    python risk_return.py
    ```

2.  When prompted, enter the stock tickers you want to analyze, separated by commas (e.g., `AAPL, MSFT, TSLA`).

The script will then fetch the data, perform the calculations, and display the risk-return scatter plot.

## Contributing

Contributions are welcome! If you have ideas for new features or improvements, feel free to fork the repository and submit a pull request.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## Contact

Abhiram Sharma - ab23.ar39@gmail.com

Project Link: [https://github.com/AbhiramSharma/Risk-vs-Return-Analyzer](https://github.com/AbhiramSharma/Risk-vs-Return-Analyzer)
