import pandas as pd

def load_and_prepare_data():
   df = pd.read_csv("D:/Arena/week 9/house-price-prediction/house_prices.csv")
   df = df.drop("Property_ID", axis=1)
   df = pd.get_dummies(
        df,
        columns=["Location", "Property_Type"],
        drop_first=True
    )
   return df