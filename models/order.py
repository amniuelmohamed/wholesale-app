from lib.enums import OrderStatus

class Order:
   def __init__(self, client_id, delivery_date, estimated_total, final_total, notes = '', status=OrderStatus.PENDING):
      self._client_id = client_id
      self._delivery_date = delivery_date
      self.estimated_total = estimated_total
      self.final_total = final_total
      self._notes = notes
      self._status = status
      
   @property
   def estimated_total(self):
      return self._estimated_total
   
   @estimated_total.setter
   def estimated_total(self, value):
      if value < 0:
         raise ValueError('Estimated total must be positive.')
      self._estimated_total = value
      
   @property
   def final_total(self):
      return self._final_total
   
   @final_total.setter
   def final_total(self, value):
      if value < 0:
         raise ValueError('Final total must be positive.')
      self._final_total = value
      
      
class OrderItem:
   def __init__(self, order_id, product_id, quantity):
      self._order_id = order_id
      self._product_id = product_id
      self.quantity = quantity
      
   @property
   def quantity(self):
      return self._quantity
   
   @quantity.setter
   def quantity(self, value):
      if value < 0:
         raise ValueError('Quantity must be positive.')
      self._quantity = value