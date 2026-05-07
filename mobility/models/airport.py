from mobility.db import get_db

def get_airport_list():
   """
   Pre: Récupère airport de la db
   Post: renvoit la db
   """
   db = get_db()
   return db.execute("""
      SELECT iata_code, name, iso_country, latitude_deg, longitude_deg FROM airport
      WHERE name IS NOT NULL
      ORDER BY name""").fetchall()