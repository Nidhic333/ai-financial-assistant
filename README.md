# 📊 AI Financial Analyst Assistant

This project is an AI-inspired financial analysis system that generates stock insights, recommendations, and visualizations based on real-time market data.

## Features

- Modular agent-based architecture (Data, Analysis, Recommendation)
- Real-time stock data using Yahoo Finance
- Trend-based decision system (Buy/Sell)
- Automatic stock price graph generation
- Flask-based web interface
- Interactive and dynamic output

## System Design

The system follows a structured pipeline where each component performs a specific task:

- Data Agent → fetches real-time stock data
- Analysis Agent → computes average price, latest price, and trend
- Recommendation Agent → generates Buy/Sell decision
- Visualization Layer → creates stock price graphs

## Project Structure

agents/

- data_agent.py
- analysis_agent.py
- recommendation_agent.py

templates/

- index.html

app.py  
requirements.txt  

## How to Run

Install dependencies:
pip install -r requirements.txt

Run the app:
python app.py


Open browser:
http://127.0.0.1:5000/


## Example

Input:

- Stock: AAPL

Output:

- Average price
- Latest price
- Trend (UP/DOWN)
- Buy/Sell recommendation
- Stock price graph

## Key Concepts

- Applied AI system design
- Data analysis and visualization
- Modular architecture (agent-based design)
- Financial data processing
- Full-stack application (Flask + Python)
