import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime, timedelta

np.random.seed(42)

n_checks = 2000
start_date = datetime(2026, 1, 1)

rows = []
for i in range(n_checks):
    # Период: до акции (январь-февраль) и после (март-апрель)
    period = "before" if i < n_checks // 2 else "after"
    if period == "before":
        date = start_date + timedelta(days=np.random.randint(0, 59))
        amount = np.random.normal(1200, 300)
    else:
        date = start_date + timedelta(days=np.random.randint(59, 120))
        amount = np.random.normal(1350, 350)  # эффект акции +150
    rows.append({
        "check_id": i + 1,
        "date": date.date(),
        "period": period,
        "amount": round(max(amount, 100), 2)
    })

df = pd.DataFrame(rows)
df.to_csv("sales_data.csv", index=False)

# Загружаем в SQLite
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)
conn.close()

print(f"Строк: {len(df)}")
print(f"До акции: {(df['period'] == 'before').sum()}")
print(f"После акции: {(df['period'] == 'after').sum()}")
