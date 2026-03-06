from src.simulation.data_generator import  (generate_categories,generate_products,generate_customers,simulate_orders)

    

if __name__ == "__main__":
    categories = generate_categories()

    products = generate_products(categories)

    customers = generate_customers()

    orders = simulate_orders(products, customers)

    print(products.head())

    print("Orders created:", len(orders))
    print(orders.head())
    
    print(customers.columns)

   
