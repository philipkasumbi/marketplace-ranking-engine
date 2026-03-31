import pandas as pd

def compute_product_metrics(orders, products):

    # 1. Orders
    sales = orders.groupby("product_id").size().reset_index(name="orders")

    # 2. Returns
    returns = orders.groupby("product_id")["returned"].sum().reset_index(name="returns")

    # 3. Merge
    metrics = sales.merge(returns, on="product_id")

    # 4. Return rate
    metrics["return_rate_observed"] = metrics["returns"] / metrics["orders"]

    # 5. Merge products
    metrics = metrics.merge(products, on="product_id")

    # 6. Revenue
    metrics["revenue"] = metrics["orders"] * metrics["price"]

    # 7. Conversion score  ✅ MUST COME BEFORE RANKING
    metrics["conversion_score"] = metrics["orders"] / metrics["orders"].max()

    # 8. Revenue score
    metrics["revenue_score"] = metrics["revenue"] / metrics["revenue"].max()

    # 9. Return penalty
    metrics["return_penalty"] = 1 - metrics["return_rate_observed"]

    # 🔟 Retention score
    repeat = orders.groupby("product_id")["repeat_within_30d"].mean().reset_index(name="retention_score")
    metrics = metrics.merge(repeat, on="product_id", how="left")

    metrics["retention_score"] = metrics["retention_score"].fillna(0)

    # 11. Ranking score  ✅ MUST COME LAST
    metrics["ranking_score"] = (
        0.30 * metrics["conversion_score"] +
        0.25 * metrics["revenue_score"] +
        0.25 * metrics["return_penalty"] +
        0.20 * metrics["retention_score"]
    )

    metrics["confidence_score"] = metrics["orders"] / (metrics["orders"] + 50)

    metrics["final_score"] = metrics["ranking_score"] * metrics["confidence_score"]



    return metrics
