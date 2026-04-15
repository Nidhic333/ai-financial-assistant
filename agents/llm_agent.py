from openai import OpenAI

class LLMAgent:
    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)

    def explain(self, symbol, analysis, recommendation):
        prompt = f"""
        Stock: {symbol}
        Avg Price: {analysis['average_price']}
        Latest Price: {analysis['latest_price']}
        Trend: {analysis['trend']}
        Recommendation: {recommendation}

        Explain simply why this recommendation is given.
        """

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content