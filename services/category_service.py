import sqlite3
from models.category import Category
from lib.helpers import check_permission

class CategoryService:
   def __init__(self, category_repo):
      self._repo = category_repo
      
   def add_category(self, current_user, name, description=None):
      if not check_permission(current_user, 'add_category'):
         raise PermissionError("You don't have permission to add categories.")
      category = Category(name, description)
      try:
         self._repo.add(category.name, category.description)
      except sqlite3.IntegrityError:
         raise ValueError(f"Category '{category.name}' already exists")
      
   def get_category_by_id(self, id):
      category = self._repo.get_by_id(id)
      if not category:
        raise ValueError(f"Category with id {id} not found")
      return category
   
   def get_category_by_name(self, name):
      category = self._repo.get_by_name(name.strip().lower())
      if not category:
         raise ValueError(f"Category '{name.capitalize()}' not found")
      return category
   
   def get_all_categories(self):
      return self._repo.get_all()
   
   def update_category(self, current_user, id, **kwargs):
      if not check_permission(current_user, 'update_category'):
         raise PermissionError("You don't have permission to update categories.")
      
      row = self.get_category_by_id(id)
      
      merged = {**dict(row), **kwargs}
      merged.pop('id', None)
      category = Category(**merged)

      clean_kwargs = {key: getattr(category, key) for key in kwargs}
      self._repo.update(id, **clean_kwargs)
   
   def delete_category(self, current_user, id):
      if not check_permission(current_user, 'delete_category'):
         raise PermissionError("You don't have permission to delete categories.")
      
      self.get_category_by_id(id)
      self._repo.delete(id)