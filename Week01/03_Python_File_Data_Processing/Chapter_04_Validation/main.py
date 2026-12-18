import pandas as pd

df = pd.read_csv("orders.csv")
# print(df.head(3))
# print(df.shape)
# # print(df.columns)
# # print(df.dtypes)
# print(df.info())
# print("")
# print(df.describe())
# print(df.isna().sum())
# print(df.loc[0,'product'])   #라벨로 접근
# print(df.iloc[0,1])          #위치로 접근

# mask = df["product"] == "Keyboard"
# print(mask)
# result = df.loc[mask]
# print(result)
# print(df[mask])

print(df.isna().sum())
df["price"] = df["price"].astype("float")
print('-----------------')
cleaned = df.dropna(subset='quantity')  #결측치 제거
print(cleaned)
print('-----------------')
filled = df.fillna({"quantity": df["quantity"].mean()})
print(filled)