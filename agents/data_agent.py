import yfinance as yf

class DataAgent:
    def get_stock_data(self, symbol):
        stock = yf.Ticker(symbol)
        return stock.history(period="1mo")