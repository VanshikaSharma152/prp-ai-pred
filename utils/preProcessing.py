import pandas as pd
import numpy as np

class PreProcessing:
    def __init__(self):
        pass

    def remove_nulls(self, df, column_name):
        df_cleaned = df.dropna(subset=[column_name]).copy()
        print(f"✅ Removed {len(df) - len(df_cleaned)} rows with nulls in '{column_name}' column.")
        return df_cleaned

    def convert_to_datetime(self, df, column_name):
        df = df.copy()
        df[column_name] = pd.to_datetime(df[column_name], errors='coerce')
        df = df.dropna(subset=[column_name])
        print(f"✅ Converted '{column_name}' to datetime and removed invalid rows.")
        return df

    def remove_duplicates(self, df, column_name):
        df_cleaned = df.drop_duplicates(subset=[column_name]).copy()
        print(f"✅ Removed {len(df) - len(df_cleaned)} duplicate rows based on '{column_name}'.")
        return df_cleaned

    def standardize_column(self, df, column_name):
        df = df.copy()
        mean_val = df[column_name].mean()
        std_val = df[column_name].std()
        if std_val == 0 or pd.isna(std_val):
            print(f"⚠️ Cannot standardize '{column_name}' — std is zero or NaN.")
            return df
        df[column_name] = (df[column_name] - mean_val) / std_val
        print(f"✅ Standardized '{column_name}' (mean={mean_val:.2f}, std={std_val:.2f}).")
        return df

    def normalize_column(self, df, column_name):
        df = df.copy()
        min_val = df[column_name].min()
        max_val = df[column_name].max()
        if min_val == max_val:
            print(f"⚠️ Cannot normalize '{column_name}' — min and max are equal.")
            return df
        df[column_name] = (df[column_name] - min_val) / (max_val - min_val)
        print(f"✅ Normalized '{column_name}' to range [0,1].")
        return df

    def remove_negative_values(self, df, column_name):
        df_cleaned = df[df[column_name] >= 0].copy()
        print(f"✅ Removed {len(df) - len(df_cleaned)} rows with negative '{column_name}' values.")
        return df_cleaned

    def sort_by_column(self, df, column_name):
        df_sorted = df.sort_values(by=column_name).reset_index(drop=True)
        print(f"✅ Sorted DataFrame by '{column_name}'.")
        return df_sorted

    def remove_zeros_and_abs(self, df, column_name):
        """
        Remove rows where column is zero and convert negative values to positive.
        """
        df = df.copy()
        initial_count = len(df)
        df = df[df[column_name] != 0]
        df[column_name] = df[column_name].abs()
        final_count = len(df)
        print(f"✅ Removed {initial_count - final_count} zero rows and converted negatives to positive in '{column_name}'.")
        return df

    def preprocess_for_prophet(self, df, date_col='ds', value_col='y', remove_outliers=True, log_transform=True, standardize=True):
        df = self.remove_nulls(df, date_col)
        df = self.convert_to_datetime(df, date_col)
        df = self.remove_duplicates(df, date_col)
        df = self.remove_zeros_and_abs(df, value_col)
        # if standardize:
        #     df = self.standardize_column(df, value_col)
        # else:
        #     df = self.normalize_column(df, value_col)
        if remove_outliers:
            upper_limit = df[value_col].quantile(0.99)
            initial_count = len(df)
            df = df[df[value_col] <= upper_limit]
            print(f"✅ Removed {initial_count - len(df)} extreme outliers above 99th percentile in '{value_col}'.")

        print(df.describe())
        # Log transform to stabilize variance
        if log_transform:
            df[value_col] = np.log1p(df[value_col])
            print(f"✅ Applied log1p transform to '{value_col}'.")

        df = self.sort_by_column(df, date_col)

        return df
