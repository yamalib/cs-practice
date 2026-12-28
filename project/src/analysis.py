from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_sales


def group_sum(records: list[dict], field: str) -> dict[str, float]:
    totals = {}
    for row in records:
        key = row[field]
        totals[key] = totals.get(key, 0.0) + row["Total"]
    return totals


def top_category(cat_totals: dict[str, float]) -> str:
    best = ""
    for cat in cat_totals:
        if best == "" or cat_totals[cat] > cat_totals[best]:
            best = cat
    return best


def revenue_by_month(records: list[dict]) -> dict[str, float]:
    months = {}
    for row in records:
        m = row["Date"].split("/")[0]
        months[m] = months.get(m, 0.0) + row["Total"]
    return months


def average_net_check(records: list[dict]) -> float:
    return sum(r["Unit price"] * r["Quantity"] for r in records) / len(records)


def run_numpy_block(records: list[dict]) -> None:
    values = np.array([r["Unit price"] for r in records])
    print("--- NumPy (анализ цен за единицу товара) ---")
    print("Форма массива цен:", values.shape)
    print("Средняя и максимальная цена товара:", round(float(values.mean()), 2), round(float(values.max()), 2))
    print("Покупок с ценой выше средней:", len(values[values > values.mean()]))

    table = np.array([[r["Unit price"], r["Quantity"]] for r in records])
    print("Форма таблицы [Цена, Количество]:", table.shape)
    print("Срез первых 3 строк [:3, :2]:\n", table[:3, :2])


def build_charts(records: list[dict], monthly: dict[str, float], cat_totals: dict[str, float]) -> None:
    Path("charts").mkdir(exist_ok=True)
    prices = [r["Unit price"] for r in records]
    totals = [r["Total"] for r in records]

    # 1. Линия по месяцам
    fig, ax = plt.subplots()
    keys = sorted(monthly.keys())
    ax.plot(keys, [monthly[k] for k in keys], marker="o")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Номер месяца")
    ax.set_ylabel("Выручка")
    fig.savefig("charts/01_by_month.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы по категориям (ось Y с нуля)
    fig, ax = plt.subplots()
    ax.bar(list(cat_totals.keys()), list(cat_totals.values()))
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка")
    ax.set_ylim(bottom=0)
    plt.xticks(rotation=20)
    fig.savefig("charts/02_by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма цен
    fig, ax = plt.subplots()
    ax.hist(prices, bins=10, edgecolor="black")
    ax.set_title("Распределение цен")
    ax.set_xlabel("Цена")
    ax.set_ylabel("Количество")
    fig.savefig("charts/03_price_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точечный график (scatter)
    fig, ax = plt.subplots()
    ax.scatter(prices, totals, alpha=0.6)
    ax.set_title("Цена товара и сумма чека")
    ax.set_xlabel("Цена")
    ax.set_ylabel("Сумма чека")
    fig.savefig("charts/04_price_vs_total.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


records = load_sales("data/source.csv")
cat_totals = group_sum(records, "Product line")
city_totals = group_sum(records, "City")
monthly = revenue_by_month(records)
best_cat = top_category(cat_totals)
best_month = top_category(monthly)

report = "\n".join([
    f"Строк в файле: {len(records)}",
    f"Общая выручка: {sum(r['Total'] for r in records):.2f}",
    f"Самая доходная категория: {best_cat} ({cat_totals[best_cat]:.2f})",
    f"Самый прибыльный месяц: {best_month}-й ({monthly[best_month]:.2f}) | по месяцам: 1-й = {monthly['1']:.2f}, 2-й = {monthly['2']:.2f}, 3-й = {monthly['3']:.2f}",
    f"Сравнение городов — Yangon: {city_totals.get('Yangon', 0.0):.2f}, Mandalay: {city_totals.get('Mandalay', 0.0):.2f}, Naypyitaw: {city_totals.get('Naypyitaw', 0.0):.2f}",
    f"Средняя чистая выручка (цена * кол-во): {average_net_check(records):.2f}",
]) + "\n"

print(report)
Path("results").mkdir(exist_ok=True)
with open("results/answers.txt", "w", encoding="utf-8") as f:
    f.write(report)

run_numpy_block(records)
build_charts(records, monthly, cat_totals)
