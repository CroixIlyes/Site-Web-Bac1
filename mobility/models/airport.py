from mobility.db import get_db

def get_airport_list():
   db = get_db()
   return db.execute(
      'SELECT * FROM airport').fetchall()