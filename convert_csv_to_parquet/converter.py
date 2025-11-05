import pandas as pd

df = pd.read_csv("files/users.csv")

df.to_parquet("files/users.parquet", engine="pyarrow", index=False)