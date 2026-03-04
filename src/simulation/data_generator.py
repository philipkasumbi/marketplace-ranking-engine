import numpy as np
import pandas as pd 

def generate_categories():
    categories = pd.DataFrame({
        "category_id": [1,2,3,4,5],
        "category_name": [
            "Electronics",
            "Fashion",
            "Books",
            "Home",
            "Beauty"
        ],
        "avg_conversion_rate": [0.05, 0.08, 0.03, 0.06, 0.09],
        "avg_return_rate": [0.15, 0.25, 0.02, 0.08, 0.05],
        "avg_margin": [0.20, 0.35, 0.10, 0.40, 0.45]
    })

    return categories


def generate_products(categories, products_per_category=100):
    products = []
    product_id = 1

    for _, row in categories.iterrows():
        for _ in range(products_per_category):
            
            conversion = np.clip(
                np.random.normal(row["avg_conversion_rate"], 0.02),
                0.001,
                0.5
            )

            return_rate = np.clip(
                np.random.normal(row["avg_return_rate"], 0.03),
                0.0,
                0.9
            )
            margin = np.clip(
                np.random.normal(row["avg_margin"], 0.05),
                0.01,
                0.9
            )

            products.append({
                "product_id": product_id,
                "category_id": row["category_id"],
                "conversion_rate": conversion,
                "return_rate": return_rate,
                "margin": margin
            })

            product_id += 1

    return pd.DataFrame(products)







