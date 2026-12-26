# Customer Orders Analysis

A small pandas project by Achraf Semcha, master's student in Data Science at WSB University, Poland.

## What it does
Using two small tables (`customers` and `orders`), the script answers:
1. How many orders does each customer have? (merge + groupby + size)
2. What is the average age per city? (groupby + mean)
3. Who are the customers from Katowice? (filtering)

These are the same ideas as SQL `JOIN`, `GROUP BY`, `COUNT`, `AVG`, and `WHERE`, written in Python with pandas.

## How to run
```bash
pip install pandas
python customer_orders_analysis.py
```

## Example output
```
Orders per customer:
Anna     2
Maria    1

Average age per city:
Katowice    35.0
Krakow      24.0
Warsaw      35.0
```

## What I learned
- Creating a DataFrame from a dictionary of lists
- `merge` with `left_on` / `right_on` to connect two tables
- `groupby` for buckets, `size()` for counting, `mean()` for average
- Filtering rows with a condition
