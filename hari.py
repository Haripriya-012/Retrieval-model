import pandas as pd

df = pd.read_csv("india_itinerary.csv")
print(df.shape)   # should show ~50 rows
print(df.head())