class Category:
   def __init__(self, name, description=None):
      self.name = name
      self._description = description

   @property
   def name(self):
      return self._name

   @name.setter
   def name(self, value):
      value = value.strip().lower()
      if not value:
         raise ValueError('Name cannot be empty.')
      self._name = value

   @property
   def description(self):
      return self._description