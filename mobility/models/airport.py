from mobility.db import get_db

def get_airport_list():
   db = get_db()
   return db.execute(
      'SELECT * FROM airport').fetchall()

class Airport:

   def __init__(self, iata_code, name, latitude_deg, longitude_deg, iso_country):
      self.iata_code = iata_code
      self.name = name
      self.latitude_deg = latitude_deg
      self.longitude_deg = longitude_deg
      self.iso_country = iso_country

   def delete(self):
      db = get_db()
      db.execute("DELETE FROM airport WHERE iata_code=?", (self.iata_code,))
      db.commit()

   def save(self):
      db = get_db()
      db.execute("INSERT INTO airport(iata_code, name, latitude_deg, longitude_deg, iso_country) VALUES(?, ?, ?, ?, ?)",
                 (self.iata_code, self.name, self.latitude_deg, self.longitude_deg, self.iso_country))
      db.commit()


   @staticmethod
   def get(iata_code: str):
      db = get_db()
      data = db.execute('SELECT * FROM airport WHERE iata_code=?', (iata_code,)).fetchone()

      if data is None:
         return None
      else:
         return Airport(data["iata_code"], data["name"], data["latitude_deg"], data["longitude_deg"], data["iso_country"])