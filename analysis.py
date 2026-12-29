import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

conn = sqlite3.connect("sales.db")

# Читаем через SQL
df = pd.read_sql_query("SELECT period, amount FROM sales", conn)
conn.close()

before = df[df["period"] == "before"]["amount"]
after = df[df["period"] == "after"]["amount"]

print(f"До: n={len(before)}, mean={before.mean():.2f}, median={before.median():.2f}")
print(f"После: n={len(after)}, mean={after.mean():.2f}, median={after.median():.2f}")

# t-тест Уэлча (не предполагаем равные дисперсии)
t_stat, p_value = stats.ttest_ind(after, before, equal_var=False)
print(f"t-статистика: {t_stat:.3f}, p-value: {p_value:.4f}")

# 95% доверительный интервал разницы средних (Уэлч)
diff = after.mean() - before.mean()
se = np.sqrt(before.var(ddof=1)/len(before) + after.var(ddof=1)/len(after))
ci_low, ci_high = diff - 1.96 * se, diff + 1.96 * se
print(f"Разница: {diff:.2f}, 95% CI: [{ci_low:.2f}; {ci_high:.2f}]")

# Визуализация распределения с общими границами бинов
bins = np.histogram_bin_edges(df["amount"], bins=30)
plt.figure(figsize=(10, 6))
plt.hist(before, bins=bins, alpha=0.6, label="До акции")
plt.hist(after, bins=bins, alpha=0.6, label="После акции")
plt.xlabel("Сумма чека")
plt.ylabel("Количество чеков")
plt.title("Распределение сумм чеков: до и после акции")
plt.legend()
plt.grid(True)
plt.savefig("comparison_plot.png")
plt.show()

# Сохраняем сводку в CSV
summary = pd.DataFrame({
    "period": ["before", "after"],
    "n": [len(before), len(after)],
    "mean": [round(before.mean(), 2), round(after.mean(), 2)],
    "median": [round(before.median(), 2), round(after.median(), 2)],
    "std": [round(before.std(), 2), round(after.std(), 2)]
})
summary.to_csv("summary.csv", index=False)
print("\nРост среднего чека: +{:.2f} ({:.1f}%)".format(
    after.mean() - before.mean(),
    (after.mean() / before.mean() - 1) * 100
))
