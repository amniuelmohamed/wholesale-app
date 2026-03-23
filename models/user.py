class User:
   def __init__(self, username, password):
      self._username = username
      self._password = password # Later: implement password strength check via the setter decorator

class Client(User):
   def __init__(self, username, password, client_role_id, company_name, vat_number, contact_name, email, phone, billing_address, shipping_address, delivery_days=None, discount_percentage=0):
      super().__init__(username, password)
      self._client_role_id = client_role_id
      self._company_name = company_name
      self._vat_number = vat_number # Later: check vat format
      self._contact_name = contact_name
      self._email = email # Later: check email format
      self._phone = phone # Later: check phone format
      self._billing_address = billing_address
      self._shipping_address = shipping_address
      self.delivery_days = delivery_days if delivery_days is not None else []
      self._discount_percentage = discount_percentage
      
   @property
   def delivery_days(self):
      return self._delivery_days
   
   @delivery_days.setter
   def delivery_days(self, days):
      for day in days:
         if day < 0 or day > 6:
            raise ValueError('Days should be between 0 and 6 ( 0->Monday, 1->Tuesday ... ).')
      self._delivery_days = days
      

class Employee(User):
   def __init__(self, username, password, employee_role_id, name):
      super().__init__(username, password)
      self._employee_role_id = employee_role_id
      self._name = name