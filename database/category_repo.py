class CategoryRepository:
   def __init__(self, conn, cursor):
      self._conn = conn
      self._cursor = cursor
      
   def add(self, name, description=None):
      query = """
         INSERT INTO categories (name, description)
         VALUES (?, ?)
      """
      self._cursor.execute(query, (name, description))
      self._conn.commit()
      
   def get_all(self):
      self._cursor.execute('SELECT * FROM categories')
      return self._cursor.fetchall()
   
   def get_by_id(self, id):
      self._cursor.execute('SELECT * FROM categories WHERE id=?', (id,))
      return self._cursor.fetchone()
   
   def get_by_name(self, name):
      self._cursor.execute('SELECT * FROM categories WHERE name=?', (name,))
      return self._cursor.fetchone()
   
   def update(self, id, **kwargs):
      fields = []
      values = []

      for key, value in kwargs.items():
         fields.append(f"{key}=?")
         values.append(value)

      if not fields:
         return

      values.append(id)
      query = f"UPDATE categories SET {', '.join(fields)} WHERE id=?"
      self._cursor.execute(query, tuple(values))
      self._conn.commit()
      
   def delete(self, id):
      self._cursor.execute('DELETE FROM categories WHERE id=?', (id,))
      self._conn.commit()