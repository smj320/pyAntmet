import pandas as pd
import sqlite3

conn = sqlite3.connect("../data/db.sqlite3")

df = pd.read_excel('../data/current_sheet.xlsx')

df.to_sql(
    name="meteorite_migration",
    con=conn,
    if_exists='replace',  # 今回は既存テーブルを上書きします
    index=False  # DataFrameのインデックスをデータベースに書き出さない
)
