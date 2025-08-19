import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense


def predict_stock_prices(df, future_days):
    data = df[['Close']]
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(data)

    X, y = [], []
    for i in range(60, len(scaled_data)):
        X.append(scaled_data[i-60:i, 0])
        y.append(scaled_data[i, 0])

    X, y = np.array(X), np.array(y)
    X = np.reshape(X, (X.shape[0], X.shape[1], 1))

    model = Sequential()
    model.add(LSTM(units=50, return_sequences=True, input_shape=(X.shape[1], 1)))
    model.add(LSTM(units=50))
    model.add(Dense(units=1))
    model.compile(optimizer='adam', loss='mean_squared_error')
    model.fit(X, y, epochs=3, batch_size=32, verbose=0)

    last_60 = scaled_data[-60:]
    future_preds = []

    input_seq = last_60.reshape(1, -1)
    input_seq = input_seq[0].tolist()

    for _ in range(future_days):
        temp_input = np.array(input_seq[-60:]).reshape(1, 60, 1)
        pred = model.predict(temp_input, verbose=0)
        input_seq.append(pred[0][0])
        future_preds.append(pred[0][0])

    future_preds = scaler.inverse_transform(np.array(future_preds).reshape(-1, 1)).flatten()

    last_date = df.index[-1]
    future_dates = pd.date_range(last_date, periods=future_days+1, freq='B')[1:]
    future_dates = future_dates.strftime('%Y-%m-%d').tolist()

    return future_preds.tolist(), future_dates
