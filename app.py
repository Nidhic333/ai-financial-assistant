from flask import Flask, render_template, request
from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.recommendation_agent import RecommendationAgent

import matplotlib.pyplot as plt
import os
import time

app = Flask(__name__)

data_agent = DataAgent()
analysis_agent = AnalysisAgent()
recommendation_agent = RecommendationAgent()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        symbol = request.form["symbol"]

        # 🔹 get data
        data = data_agent.get_stock_data(symbol)

        # 🔹 analyze
        analysis = analysis_agent.analyze(data)

        # 🔹 recommend
        recommendation = recommendation_agent.recommend(analysis)

        # 🔹 ensure static folder exists
        os.makedirs("static", exist_ok=True)

        # 🔹 create graph
        plt.figure()
        data["Close"].plot(title=f"{symbol} Price Trend")

        graph_path = f"static/{symbol}_{int(time.time())}.png"

        plt.savefig(graph_path)
        plt.close()

        # 🔹 explanation
        explanation = f"The stock shows a {analysis['trend']} trend. Based on this, the recommendation is {recommendation}."

        # 🔹 result
        result = {
            "analysis": analysis,
            "recommendation": recommendation,
            "explanation": explanation,
            "graph": graph_path
        }

        return render_template("index.html", result=result)

    return render_template("index.html", result=None)


if __name__ == "__main__":
    app.run(debug=True)