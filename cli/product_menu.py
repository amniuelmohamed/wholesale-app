from lib.helpers import check_permission
from cli.category_menu import pick_category

def print_products(products, current_user):
   if not products:
      print("No products found.")
      return
   
   for p in products:
      print(f"{p['sku']} - {p['name']} - €{p['price_per_kg']}/kg")
      print(f"\tUnit: {p['selling_unit']} | Weight: {p['approximate_weight_kg']} kg")
      
      # show sensitive fields only to employees
      if check_permission(current_user, 'update_product'):
         print(f"\tActive: {p['active']} | Visible to: {p['visible_to']}")


def list_products(product_service, current_user=None):
   products = product_service.get_all_products()
   print_products(products, current_user)
   


def pick_product(product_service):
   products = product_service.get_all_products()

   if not products:
      print("No products found.")
      return None

   for i, p in enumerate(products):
      print(f"{i+1}. [{p['sku']}] {p['name']} - €{p['price_per_kg']}/kg")

   choice = int(input("Pick: ")) - 1

   if choice < 0 or choice >= len(products):
      raise ValueError(f"You must choose a number between 1 and {len(products)}")

   return products[choice]


def add_product_prompt(product_service, category_service, current_user):
   print("Select category:")
   category = pick_category(category_service)
   if not category:
      return

   sku = input("SKU: ").strip()
   name = input("Name: ").strip()
   description = input("Description (optional): ").strip()
   price_per_kg = float(input("Price/kg (€): ").strip())
   selling_unit = input("Selling unit (kg/piece): ").strip()
   approximate_weight = float(input("Approximate weight (kg): ").strip())
   visible_to = []
   # later: pick from client roles

   product_service.add_product(
      current_user,
      sku=sku,
      name=name,
      description=description or None,
      category_id=category['id'],
      price_per_kg=price_per_kg,
      selling_unit=selling_unit,
      approximate_weight_kg=approximate_weight,
      visible_to=visible_to
   )
   print("Product added.")


def update_product_prompt(product_service, category_service, current_user):
   product = pick_product(product_service)
   if not product:
      return
 
   choice = input(
      "What do you want to update?\n"
      "1. Name\n"
      "2. Description\n"
      "3. Category\n"
      "4. Price per kg\n"
      "5. Selling unit\n"
      "6. Approximate weight\n"
      "7. Visible to\n"
      "Choice: "
   ).strip()

   if choice == "1":
      new_name = input("Enter the new name: ").strip()
      product_service.update_product(current_user, product['id'], name=new_name)
      print("Product name updated.")
   elif choice == "2":
      new_description = input("Enter the new description: ").strip()
      product_service.update_product(current_user, product['id'], description=new_description or None)
      print("Product description updated.")
   elif choice == "3":
      print("Select category:")
      category = pick_category(category_service)
      if not category:
         return
      product_service.update_product(current_user, product['id'], category_id=category['id'])
      print("Product category updated.")
   elif choice == "4":
      new_price_per_kg = float(input("Enter the new price/kg (€): ").strip())
      product_service.update_product(current_user, product['id'], price_per_kg=new_price_per_kg)
      print("Product price updated.")
   elif choice == "5":
      new_selling_unit = input("Enter the new selling unit (kg/piece): ").strip()
      product_service.update_product(current_user, product['id'], selling_unit=new_selling_unit)
      print("Product selling unit updated.")
   elif choice == "6":
      new_approximate_weight_kg = float(input("Enter the new approximate weight (kg): ").strip())
      product_service.update_product(current_user, product['id'], approximate_weight_kg=new_approximate_weight_kg)
      print("Product approximate weight updated.")
   elif choice == "7":
      # later: pick from client roles
      new_visible_to = []
      product_service.update_product(current_user, product['id'], visible_to=new_visible_to)
      print("Product visibility updated.")
   else:
      print("Invalid option.")


def delete_product_prompt(product_service, current_user):
   product = pick_product(product_service)
   if not product:
      return

   confirm = input(f"Are you sure you want to delete '{product['name']}'? (y/n): ").strip().lower()
   if confirm != "y":
      print("Cancelled.")
      return

   product_service.delete_product(current_user, product['id'])
   print("Product deleted.")


def toggle_active_prompt(product_service, current_user):
   product = pick_product(product_service)
   if not product:
      return
   
   product_service.toggle_active(current_user, product['id'])
   print(f"Product {'activated' if not product['active'] else 'deactivated'}.")


def filter_by_category_prompt(product_service, category_service, current_user):
   print("Select category:")
   category = pick_category(category_service)
   if not category:
      return
   
   products = product_service.get_products_by_category(category['id'])
   print_products(products, current_user)


def product_menu(product_service, category_service, current_user=None):
   while True:
      print("\n=== Products ===")
      print("1. List products")
      print("2. List products by category")

      if check_permission(current_user, 'add_product'):
         print("3. Add product")
      if check_permission(current_user, 'update_product'):
         print("4. Update product")
      if check_permission(current_user, 'update_product'):
         print("5. Activate/Desactivate product")
      if check_permission(current_user, 'delete_product'):
         print("6. Delete product")

      print("0. Back")

      choice = input("\nChoose: ").strip()

      try:
         if choice == "1":
               list_products(product_service, current_user)
         elif choice == "2":
               filter_by_category_prompt(product_service, category_service, current_user)
         elif choice == "3":
               add_product_prompt(product_service, category_service, current_user)
         elif choice == "4":
               update_product_prompt(product_service, category_service, current_user)
         elif choice == "5":
               toggle_active_prompt(product_service, current_user)
         elif choice == "6":
               delete_product_prompt(product_service, current_user)
         elif choice == "0":
               return
         else:
               print("Please choose a valid option.")
      except PermissionError as e:
         print(f"Permission Error: {e}")
      except ValueError as e:
         print(f"Error: {e}")
      except Exception as e:
         print(f"Unexpected error: {e}")