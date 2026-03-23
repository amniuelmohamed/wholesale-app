from enum import Enum

class SellingUnit(Enum):
   KG = 'kg'
   PIECE = 'piece'
   
class OrderStatus(Enum):
   PENDING = 'pending'
   CONFIRMED = 'confirmed'
   CANCELLED = 'cancelled'
   DELIVERED = 'delivered'