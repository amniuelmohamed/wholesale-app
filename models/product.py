from lib.enums import SellingUnit

class Product:
   def __init__(self, sku, name, description, category_id, price_per_kg, visible_to=None, selling_unit=SellingUnit.KG, approximate_weight_kg = 1, active = True):
      self._sku = sku.strip().upper()
      self.name = name
      self._description = description
      self.category_id = category_id
      self.price_per_kg = price_per_kg
      self._visible_to = visible_to if visible_to is not None else []
      self.selling_unit = selling_unit
      self.approximate_weight_kg = approximate_weight_kg
      self._active = bool(active)
      
   @property
   def name(self):
      return self._name
   
   @name.setter
   def name(self, value):
      value = value.strip()
      if not value:
         raise ValueError('Name cannot be empty.')
      self._name = value
      
   @property
   def description(self):
      return self._description
   
   @property
   def sku(self):
      return self._sku

   @property
   def visible_to(self):
      return self._visible_to
   
   @property
   def active(self):
      return self._active
      
   @property
   def price_per_kg(self):
      return self._price_per_kg
   
   @price_per_kg.setter
   def price_per_kg(self, value):
      if value <= 0:
         raise ValueError('Price must be greater than zero.')
      self._price_per_kg = value
      
   @property
   def approximate_weight_kg(self):
      return self._approximate_weight_kg
   
   @approximate_weight_kg.setter
   def approximate_weight_kg(self, value):
      if value <= 0:
         raise ValueError('Weight must be greater than zero.')
      self._approximate_weight_kg = value
      
   @property
   def selling_unit(self):
      return self._selling_unit

   @selling_unit.setter
   def selling_unit(self, value):
      if isinstance(value, SellingUnit):
         self._selling_unit = value.value  # store as string 'kg'/'piece'
      elif value in [u.value for u in SellingUnit]:
         self._selling_unit = value        # already a valid string
      else:
         valid = [u.value for u in SellingUnit]
         raise ValueError(f"selling_unit must be one of {valid}")
      
   @property
   def category_id(self):
      return self._category_id

   @category_id.setter
   def category_id(self, value):
      if not isinstance(value, int) or value <= 0:
         raise ValueError('category_id must be a positive integer.')
      self._category_id = value