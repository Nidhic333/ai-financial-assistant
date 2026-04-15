class AnalysisAgent:
    def analyze(self, data):
        avg_price = data["Close"].mean()
        latest_price = data["Close"].iloc[-1]

        trend = "UP 📈" if latest_price > avg_price else "DOWN 📉"

        return {
            "average_price": round(avg_price, 2),
            "latest_price": round(latest_price, 2),
            "trend": trend
        }