from src.simulation.data_generator import  (
    generate_categories,
    generate_products,
    generate_customers,
    simulate_orders,
    simulate_repeat_behavior
    )

from src.metrics.product_metrics import (
    compute_product_metrics
)

    

if __name__ == "__main__":
    categories = generate_categories()

    products = generate_products(categories)

    customers = generate_customers()

    orders = simulate_orders(products, customers)
    orders = simulate_repeat_behavior(orders, products)


    metrics = compute_product_metrics(orders, products)

    # print(products.head())

    # print("Orders created:", len(orders))
    # print(orders.head())
    
    # print(customers.columns)


    print("=== WITHOUT CONFIDENCE ===")
    print(metrics.sort_values("ranking_score", ascending=False).head(5))

    print("\n=== WITH CONFIDENCE ===")
    print(metrics.sort_values("final_score", ascending=False).head(5))


    print(metrics.head())

    print(metrics.sort_values("ranking_score", ascending=False).head(10))




   
