class Address:
   def __init__(self, street, number, zip_code, city, country):
      self._street = street
      self.number = number
      self.zip_code = zip_code
      self._city = city
      self._country = country
      
   @property
   def number(self):
      return self._number
   
   @number.setter
   def number(self, value):
      if value < 0:
         raise ValueError('Street number must be positive.')
      self._number = value
      
   @property
   def zip_code(self):
      return self._zip_code
   
   @zip_code.setter
   def zip_code(self, value):
      if value < 0:
         raise ValueError('Zip code must be positive.')
      self._zip_code = value
      