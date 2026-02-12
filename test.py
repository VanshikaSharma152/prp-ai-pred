from repository.transaction import transaction
from models.arimaModel import UserMonthModel
from utils.preProcessing import PreProcessing
import pandas as pd


obj = transaction()
pre = PreProcessing()
df = obj.get_all_transactions("970864")
df = df.groupby('ds', as_index=False)['y'].sum()
df = pre.preprocess_for_prophet(df, date_col='ds', value_col='y', remove_outliers=True, log_transform=False, standardize=False)
print(df.head())
print(df.dtypes)
print(df.isnull().sum())
print(df['ds'].nunique(), len(df))
print(df['y'].describe())

model = UserMonthModel()
model.train(df)
forecast = model.forecast(6)
print(forecast.head())