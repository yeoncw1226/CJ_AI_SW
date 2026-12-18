import pandas as pd

# 터미널에서 한글을 두 칸 너비로 계산
pd.set_option("display.unicode.east_asian_width", True)

df = pd.read_csv("kbo.csv")
# print(df.head())
# print(df.info())
# print(df.describe())

# result = df.groupby(["연도", "팀"], as_index=False).sum()
# print(result.to_string(index=False))

# grouped = df.groupby("팀")
# print(grouped.get_group("한화"))


# df2 = pd.read_csv("orders.csv")
# df2["quantity"] = pd.to_numeric(df2["quantity"], errors="coerce")
# df2["amount"] = df2["quantity"] * df2["price"]

# result = df2.groupby("product").agg(
#     order_count=("order_id", "count"),
#     total_quantity=("quantity", "sum"),
#     avg_quantity=("quantity", "mean"),
#     total_amount=("amount", "sum"),
#     avg_amount=("amount", "mean"),
# )

# result = result.sort_values(by="total_amount", ascending=False)
# print(result)

df3 = pd.read_csv("orders.csv")
df4 = pd.read_csv("employees.csv")
result = pd.concat([df3,df4])
print(result)
print('\n------------------------\n')
result = pd.merge(df3,df4,how="cross")
print(result)
#cross join: 연결 조건 없이 양쪽 데이터 모든 조합 생성