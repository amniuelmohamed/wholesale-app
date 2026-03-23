import json

class ProductRepository:
   def __init__(self, conn, cursor):
      self._conn = conn
      self._cursor = cursor
      
   def _deserialize(self, row):
      if row is None:
         return None
      row = dict(row)
      row['visible_to'] = json.loads(row['visible_to'] or '[]')
      row['active'] = bool(row['active'])
      return row
      
   def add(self, sku, name, category_id, price_per_kg, description=None, visible_to=None, selling_unit='kg', approximate_weight_kg=1, active=True):
      visible_to = json.dumps(visible_to or [])
      active = int(active)
      selling_unit = selling_unit.value if hasattr(selling_unit, 'value') else selling_unit
      
      query = """
         INSERT INTO products (sku, name, description, category_id, price_per_kg, visible_to, selling_unit, approximate_weight_kg, active)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
      """
      self._cursor.execute(query, (sku, name, description, category_id, price_per_kg, visible_to, selling_unit, approximate_weight_kg, active))
      self._conn.commit()
      
   def get_all(self):
      self._cursor.execute('SELECT * FROM products')
      return [self._deserialize(row) for row in self._cursor.fetchall()]
   
   def get_by_id(self, id):
      self._cursor.execute('SELECT * FROM products WHERE id=?', (id,))
      return self._deserialize(self._cursor.fetchone())
   
   def get_by_sku(self, sku):
      self._cursor.execute('SELECT * FROM products WHERE sku=?', (sku,))
      return self._deserialize(self._cursor.fetchone())
   
   def get_by_category(self, category_id):
      self._cursor.execute('SELECT * FROM products WHERE category_id=?', (category_id,))
      return [self._deserialize(row) for row in self._cursor.fetchall()]
   
   def update(self, id, **kwargs):
      if 'visible_to' in kwargs:
         kwargs['visible_to'] = json.dumps(kwargs['visible_to'])
      if 'active' in kwargs:
         kwargs['active'] = int(kwargs['active'])
      if 'selling_unit' in kwargs:
         kwargs['selling_unit'] = kwargs['selling_unit'].value if hasattr(kwargs['selling_unit'], 'value') else kwargs['selling_unit']

      fields = list(kwargs.keys())
      values = list(kwargs.values())

      if not fields:
         return   # nothing to update

      values.append(id)
      query = f"UPDATE products SET {', '.join(f'{f}=?' for f in fields)} WHERE id=?"
      self._cursor.execute(query, tuple(values))
      self._conn.commit()
   
   def delete(self, id):
      self._cursor.execute('DELETE FROM products WHERE id=?', (id,))
      self._conn.commit()