from flask import Flask, render_template, request, jsonify
import yfinance as yf
import pandas as pd
from model.lstm_model import predict_stock_prices
from utils.data_utils import calculate_ema_volume

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        stock = data['stock'].upper()
        period = int(data['period'])

        # Fetch historical data
        df = yf.download(stock, period="2y")

        # Check for empty or missing columns
        if df.empty or 'Close' not in df.columns or 'Volume' not in df.columns:
            return jsonify({"error": f"No valid data found for stock symbol '{stock}'"}), 400

        df.dropna(inplace=True)
        df['EMA'], df['Volume'] = calculate_ema_volume(df)

        # Predict using LSTM
        predicted_prices, future_dates = predict_stock_prices(df, period)

        result = {
                  "dates": df.index.strftime('%Y-%m-%d').tolist(),     # ✅ index is valid
                  "actual": df[['Close']].squeeze().tolist(),
                  "ema": df[['EMA']].squeeze().tolist(),
                  "volume": df[['Volume']].squeeze().tolist(),
                    # ✅ Series to list
                  "predicted": predicted_prices,                       # already a list
                  "future_dates": future_dates,                        # already a list
                  "stock": stock.upper()
              }


        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



if __name__ == '__main__':
    app.run(debug=True)
