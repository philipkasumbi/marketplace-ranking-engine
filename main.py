from src.simulation.data_generator import generate_categories,generate_products

if __name__ == "__main__":
    categories = generate_categories()

    products = generate_products(categories)

    print(products.head())
    
   
