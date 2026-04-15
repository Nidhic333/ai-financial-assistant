class RecommendationAgent:
    def recommend(self, analysis):
        if analysis["trend"] == "UP 📈":
            return "BUY ✅"
        else:
            return "SELL ❌"