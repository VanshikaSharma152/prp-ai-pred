from statsmodels.tsa.statespace.sarimax import SARIMAX
import pandas as pd

class UserMonthModel:
    def __init__(self, order=(1, 1, 1), seasonal_order=(0, 0, 0, 0)):
        """
        order: (p, d, q)
        seasonal_order: (P, D, Q, s) for seasonal effects (s=12 for monthly seasonality)
        """
        self.order = order
        self.seasonal_order = seasonal_order
        self.model = None
        self.results = None

    def train(self, df):
        """
        Train SARIMAX model.
        df must have two columns:
          ds -> datetime
          y  -> numeric value
        """
        print("Training user month model...")
        df = df.copy()
        df['ds'] = pd.to_datetime(df['ds'])
        df.set_index('ds', inplace=True)
        self.model = SARIMAX(df['y'], order=self.order, seasonal_order=self.seasonal_order)
        self.results = self.model.fit(disp=False)
        print("Model trained successfully.")

    def forecast(self, periods):
        """
        Forecast future values.
        'periods' is the number of months to forecast.
        """
        print(f"Forecasting for {periods} periods...")
        if self.results is None:
            raise ValueError("Model not trained yet. Please call train(df) first.")

        start = len(self.results.data.endog)
        end = start + periods - 1

        forecast = self.results.get_forecast(steps=periods)
        forecast_df = forecast.summary_frame()
        forecast_df.reset_index(inplace=True)
        forecast_df.rename(columns={'index': 'ds', 'mean': 'yhat'}, inplace=True)

        print("Forecasting completed.")
        return forecast_df
