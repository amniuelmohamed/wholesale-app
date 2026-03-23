from database.database import Database
from services.category_service import CategoryService
from services.product_service import ProductService
from cli.category_menu import category_menu
from cli.product_menu import product_menu

def main():
    db = Database("wholesale.db")
    db.create_tables()

    category_service = CategoryService(db.categories)
    product_service = ProductService(db.products, category_service)

    # temporary employee user until login is built
    current_user = {
        'id': 1,
        'name': 'Admin',
        'permissions': [
            'add_category', 'update_category', 'delete_category',
            'add_product', 'update_product', 'delete_product'
        ]
    }

    while True:
        print("\n=== Wholesale App ===")
        print("1. Categories")
        print("2. Products")
        print("0. Exit")

        choice = input("\nChoose: ").strip()

        if choice == "1":
            category_menu(category_service, current_user)
        elif choice == "2":
            product_menu(product_service, category_service, current_user)
        elif choice == "0":
            db.close()
            print("Goodbye! 👋")
            break
        else:
            print("❌ Please choose a valid option.")

if __name__ == "__main__":
    main()