def calculate_ema_volume(df, span=20):
    ema = df['Close'].ewm(span=span, adjust=False).mean()
    volume = df['Volume']
    return ema, volume
