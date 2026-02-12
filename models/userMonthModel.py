from prophet import Prophet

class userMonthModel:
    def __init__(self):
        self.model = Prophet()

    def forecast(self, periods):
        print(f"Forecasting for {periods} periods...")
        future = self.model.make_future_dataframe(periods=periods, freq='M')
        forecast = self.model.predict(future)
        return forecast
    
    def train(self, df):
        print("Training user month model...")
        self.model.fit(df)
        print("Model trained successfully.")