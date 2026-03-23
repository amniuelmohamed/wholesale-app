class ClientRole:
   def __init__(self, name, slug, description, default_delivery_days=None):
      self._name = name
      self._slug = slug
      self._description = description
      self.default_delivery_days = default_delivery_days if default_delivery_days is not None else [] # 0->Monday, 1->Tuesday ...
      
      
   @property
   def default_delivery_days(self):
      return self._default_delivery_days
   
   @default_delivery_days.setter
   def default_delivery_days(self, days):
      for day in days:
         if day < 0 or day > 6:
            raise ValueError('Days should be between 0 and 6 ( 0->Monday, 1->Tuesday ... ).')
      self._default_delivery_days = days
      
      
class EmployeeRole:
   def __init__(self, name, permissions):
      self._name = name
      self._permissions = permissions