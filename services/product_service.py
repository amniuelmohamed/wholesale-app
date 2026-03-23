from models.product import Product
from lib.helpers import check_permission


class ProductService:
   def __init__(self, product_repo, category_service):
      self._repo = product_repo
      self._category_service = category_service
      
   def add_product(self, current_user, sku, name, category_id, price_per_kg,
                description=None, visible_to=None,
                selling_unit='kg', approximate_weight_kg=1, active=True):
      
      if not check_permission(current_user, 'add_product'):
         raise PermissionError("You don't have permission to add products.")
    
      # 1. check category exists
      self._category_service.get_category_by_id(category_id)
      
      # 2. check SKU unique
      sku = sku.strip().upper()
      if self._repo.get_by_sku(sku):
         raise ValueError(f"Product with SKU '{sku}' already exists")

      # 3. instantiate model → triggers all model validations
      product = Product(
         sku=sku,
         name=name,
         description=description,
         category_id=category_id,
         price_per_kg=price_per_kg,
         visible_to=visible_to,
         selling_unit=selling_unit,
         approximate_weight_kg=approximate_weight_kg,
         active=active
      )
      
      # 4. only save if model is valid
      self._repo.add(
         sku=product.sku,
         name=product.name,
         description=product.description,
         category_id=product.category_id,
         price_per_kg=product.price_per_kg,
         visible_to=product.visible_to,
         selling_unit=product.selling_unit,
         approximate_weight_kg=product.approximate_weight_kg,
         active=product.active
      )
      
   def get_product_by_id(self, id):
      product = self._repo.get_by_id(id)
      if not product:
        raise ValueError(f"Product with id {id} not found")
      return product
   
   def get_products_by_category(self, category_id):
      self._category_service.get_category_by_id(category_id) # check if category exists
      return self._repo.get_by_category(category_id)
      
   def get_all_products(self):
      return self._repo.get_all()
   
   def update_product(self, current_user, id, **kwargs):
      if not check_permission(current_user, 'update_product'):
         raise PermissionError("You don't have permission to update products.")
      
      if 'sku' in kwargs:
         raise ValueError('SKU cannot be changed after creation.')

      # get existing row
      row = self._repo.get_by_id(id)
      if not row:
         raise ValueError(f'Product with id {id} not found.')

      # DB-level checks
      if 'category_id' in kwargs:
         self._category_service.get_category_by_id(kwargs['category_id'])

      # merge + validate via model
      merged = {**row, **kwargs}  # ← cleaner than manual dict
      merged.pop('id', None)
      product = Product(**merged)

      # extract clean values for only changed fields
      clean_kwargs = {key: getattr(product, key) for key in kwargs}

      self._repo.update(id, **clean_kwargs)
   
   def delete_product(self, current_user, id):
      if not check_permission(current_user, 'delete_product'):
         raise PermissionError("You don't have permission to delete products.")
      
      self.get_product_by_id(id)
      self._repo.delete(id)
      
   def toggle_active(self, current_user, id):
      if not check_permission(current_user, 'update_product'):
         raise PermissionError("You don't have permission to update products.")
      
      product = self.get_product_by_id(id)
      self._repo.update(id, active=not product['active'])