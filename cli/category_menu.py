from lib.helpers import check_permission
 
 
def list_categories(category_service):
   categories = category_service.get_all_categories()

   if not categories:
      print("No categories found.")
      return

   for category in categories:
      print(f"{category['name'].upper()}: {category['description'] or 'No description'}")


def pick_category(category_service):
   categories = category_service.get_all_categories()

   if not categories:
      print("No categories found.")
      return None

   for i, cat in enumerate(categories):
      print(f"{i+1}. {cat['name']}")

   choice = int(input("Pick: ")) - 1

   if choice < 0 or choice >= len(categories):
      raise ValueError(f"You must choose a number between 1 and {len(categories)}")

   return categories[choice]


def add_category_prompt(category_service, current_user):
   name = input("Name: ").strip()
   description = input("Description (optional): ").strip()

   category_service.add_category(current_user, name=name, description=description or None)
   print("Category added.")


def update_category_prompt(category_service, current_user):
    category = pick_category(category_service)
    if not category:
        return
 
    choice = input(
        "What do you want to update?\n"
        "1. Name\n"
        "2. Description\n"
        "Choice: "
    ).strip()
 
    if choice == "1":
        new_name = input("Enter the new name: ").strip()
        category_service.update_category(current_user, category['id'], name=new_name)
        print("Category name updated.")
    elif choice == "2":
        new_description = input("Enter the new description: ").strip()
        category_service.update_category(current_user, category['id'], description=new_description or None)
        print("Category description updated.")
    else:
        print("Invalid option.")


def delete_category_prompt(category_service, current_user):
    category = pick_category(category_service)
    if not category:
        return
 
    confirm = input(f"Are you sure you want to delete '{category['name']}'? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        return
 
    category_service.delete_category(current_user, category['id'])
    print("Category deleted.")


def category_menu(category_service, current_user=None):
   while True:
      print("\n=== Categories ===")
      print("1. List categories")

      if check_permission(current_user, 'add_category'):
         print("2. Add category")
      if check_permission(current_user, 'update_category'):
         print("3. Update category")
      if check_permission(current_user, 'delete_category'):
         print("4. Delete category")

      print("0. Back")

      choice = input("\nChoose: ").strip()

      try:
         if choice == "1":
               list_categories(category_service)
         elif choice == "2":
               add_category_prompt(category_service, current_user)
         elif choice == "3":
               update_category_prompt(category_service, current_user)
         elif choice == "4":
               delete_category_prompt(category_service, current_user)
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