-- 1. Количество чеков и средний чек по периодам
SELECT period, COUNT(*) AS checks, ROUND(AVG(amount), 2) AS avg_check
FROM sales
GROUP BY period;

-- 2. Суммарная выручка по периодам
SELECT period, ROUND(SUM(amount), 2) AS revenue
FROM sales
GROUP BY period;

-- 3. Распределение чеков по диапазонам сумм
SELECT period,
       CASE
           WHEN amount < 1000 THEN 'до 1000'
           WHEN amount < 1500 THEN '1000-1500'
           ELSE '1500+'
       END AS bucket,
       COUNT(*) AS cnt
FROM sales
GROUP BY period, bucket
ORDER BY period, bucket;

-- 4. Сравнение среднего чека: до vs после (оконная функция)
SELECT period,
       ROUND(AVG(amount) OVER (PARTITION BY period), 2) AS avg_check
FROM sales
LIMIT 4;