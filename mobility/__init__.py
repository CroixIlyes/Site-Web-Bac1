import os
from flask import Flask, render_template, request
from mobility.emissions import (distance, emission)
from mobility.airport import get_airport_list
from mobility.db import get_db

def create_app():
    app = Flask(__name__, instance_relative_config=True)
      # existing code omitted

    app.config.from_mapping(
               SECRET_KEY='dev',
               DATABASE=os.path.join(app.instance_path, 'db.sqlite')
            )
    from . import airport
    with app.app_context():
        app.register_blueprint(airport.bp)
        app.add_url_rule('/', endpoint='index')

      # existing code omitted
      # ensure the instance folder exists
    try:
          os.makedirs(app.instance_path)
    except OSError:
          pass
    

    # All the pages in the websites
    @app.route('/Ilyes')
    def ilyes():
        return render_template('Ilyes.html') # page de Ilyes
    @app.route('/Safwene')
    def safwene():
        return render_template('Safwene.html') # page de Safwène
    @app.route('/Nada')
    def nada():
        return render_template ('Nada.html') # page de Nada
    @app.route('/Emeline')
    def emeline():
        return render_template ('Emeline.html') # page de Émeline
    @app.route('/about')
    def about():
        return render_template('about.html') # page about
    @app.route('/graph1', methods = ["POST", "GET"])
    def graph1():
        db = get_db()
        total = 0
        dates = db.execute("SELECT DISTINCT flight_date FROM flight WHERE iata_departure = ? OR iata_arrival = ?", ("LGG", "LGG")).fetchall() 

        if request.method == "POST" : 
                date1 = request.form.get("date1")
                date2 = request.form.get("date2")
                flights = db.execute("""SELECT departure.latitude_deg, departure.longitude_deg,arrival.latitude_deg, arrival.longitude_deg, aircraft.aircraft_type FROM flight JOIN airport AS departure ON departure.iata_code = flight.iata_departure JOIN airport AS arrival ON arrival.iata_code = flight.iata_arrival JOIN aircraft ON aircraft.iata_aircraft = flight.iata_aircraft WHERE flight_date BETWEEN ? AND ? AND (iata_departure = ? OR iata_arrival = ?) AND departure.latitude_deg IS NOT NULL AND departure.longitude_deg IS NOT NULL AND arrival.latitude_deg IS NOT NULL AND arrival.longitude_deg IS NOT NULL""", (date1, date2, "LGG", "LGG")).fetchall()
                total = 0
                for f in flights:
                   lat1, lon1, lat2, lon2, air_type = f
                   dist = distance(lat1, lon1, lat2, lon2)
                   if air_type == "L":
                       t = 0
                   elif air_type == "M":
                       t = 1
                   elif air_type == "H":
                       t = 2 
                   else:
                       t = 3
                   total += emission(dist, t)

        return render_template('graph1.html', 
                               dates = dates,
                               total = total)
    @app.route('/graph2')
    def graph2():
        db = get_db()
        result_graphic = []

        mapping = {
            "L": 0,
            "M": 1,
            "H": 2,
            "J": 3
        }

        for aircraft_type in ["L", "M", "H", "J"]:

            rows = db.execute("""
                SELECT iata_departure, iata_arrival
                FROM flight
                JOIN aircraft
                ON flight.iata_aircraft = aircraft.iata_aircraft
                WHERE aircraft_type = ?
            """, (aircraft_type,)).fetchall()

            emission_totale = 0
            count = 0

            for row in rows:

                iata_dep = row[0]
                iata_arr = row[1]

                coor_dep = db.execute("""
                    SELECT latitude_deg, longitude_deg
                    FROM airport
                    WHERE iata_code = ?
                """, (iata_dep,)).fetchone()

                coor_arr = db.execute("""
                    SELECT latitude_deg, longitude_deg
                    FROM airport
                    WHERE iata_code = ?
                """, (iata_arr,)).fetchone()

                if coor_dep is None or coor_arr is None:
                    continue

                la_distance = distance(
                    coor_dep[0],
                    coor_dep[1],
                    coor_arr[0],
                    coor_arr[1]
                )

                emission_totale += emission(
                    la_distance,
                    mapping[aircraft_type]
                )

                count += 1

            if count > 0:
                moyenne = round(emission_totale / count, 2)
            else:
                moyenne = 0

            result_graphic.append(moyenne)

        return render_template(
            'graph2.html',
            result_graphic=result_graphic
        )
    @app.route('/graph3')
    def graph3():
        db = get_db()
        airports_list = get_airport_list()
        selected_airport = request.args.get("airport")

        co2_data = {}
        co2_percent = {}

        if selected_airport:
            flights = db.execute("""
                SELECT 
                    c.name AS country_name,
                    a.aircraft_type,
                    dep.latitude_deg as lat1,
                    dep.longitude_deg as lon1,
                    arr.latitude_deg as lat2,
                    arr.longitude_deg as lon2
                FROM flight f
                JOIN aircraft a ON f.iata_aircraft = a.iata_aircraft
                JOIN airport dep ON f.iata_departure = dep.iata_code
                JOIN airport arr ON f.iata_arrival = arr.iata_code
                JOIN country c ON arr.iso_country = c.iso_country
                WHERE f.iata_departure = ?
                AND strftime('%Y', f.flight_date) = '2025'                 
            """, (selected_airport,)).fetchall()

            mapping = {"S": 0, "M": 1, "H": 2, "J": 3}

            for f in flights:
                if f["aircraft_type"] in mapping and None not in (f["lat1"], f["lon1"], f["lat2"], f["lon2"]):
                    
                    co2 = emission(
                        distance(f["lat1"], f["lon1"], f["lat2"], f["lon2"]),
                        mapping[f["aircraft_type"]]
                    )

                    country = (f["country_name"] or "").strip() or "Unknown"
                    co2_data[country] = co2_data.get(country, 0) + co2

            
            items = sorted(co2_data.items(), key=lambda x: x[1], reverse=True)
            co2_data = dict(items[:10])
            others = sum(v for _, v in items[10:])
            if others:
                co2_data["Others"] = others

            
            total = sum(co2_data.values()) or 1
            co2_percent = {
                k: round((v / total) * 100, 1)
                for k, v in co2_data.items()
            }

        return render_template(
            "graph3.html",
            airports_list=airports_list,
            selected_airport=selected_airport,
            co2_data=co2_data,
            co2_percent=co2_percent
        )
    @app.route('/graph4')
    def graph4():
        db = get_db()
        flight = db.execute("SELECT  COUNT(*) FROM flight").fetchone()[0]
        season_data = db.execute("""SELECT CASE
            WHEN strftime('%m', flight_date) IN ('12','01','02') THEN 'Hiver'
            WHEN strftime('%m', flight_date) IN ('03','04','05') THEN 'Printemps'
            WHEN strftime('%m', flight_date) IN ('06','07','08') THEN 'Été'
            WHEN strftime('%m', flight_date) IN ('09','10','11') THEN 'Automne'
            END as season,
            COUNT(*) as count
            FROM flight
            GROUP BY season""").fetchall()
        seasons = {
                    "Hiver": 0,
                    "Printemps": 0,
                    "Été": 0,
                    "Automne": 0
        }
        for i in season_data:
            seasons[i["season"]] = i["count"]
        return render_template('graph4.html', seasons=seasons) 
    @app.route('/graph')
    def graph():
        db = get_db()
        

        return render_template ('graph.html')
    @app.route('/statistique')
    def statistique():
        """
        Pre: On récupère airline, airport, country, aircraft et flight de la db et on les regroupe en airports et airlines.

        Post: on renvoit le tout trié sans les données vides

        """
        db = get_db()

        airline = db.execute("SELECT COUNT(*) FROM airline").fetchone()[0]
        airport = db.execute("SELECT COUNT(*) FROM airport").fetchone()[0]
        country = db.execute("SELECT COUNT(*) FROM country").fetchone()[0]
        aircraft = db.execute("SELECT COUNT(*) FROM aircraft").fetchone()[0]
        flight = db.execute("SELECT COUNT(*) FROM flight").fetchone()[0]

        airports = db.execute("""
            SELECT airport.name, COUNT(*) as total FROM flight
            JOIN airport ON flight.iata_arrival = airport.iata_code
            GROUP BY airport.iata_code ORDER BY total DESC """).fetchall()

        airlines = db.execute("""
            SELECT airline.name, COUNT(*) as total FROM flight
            JOIN airline ON flight.iata_airline = airline.iata_airline
            WHERE airline.name IS NOT NULL GROUP BY airline.iata_airline 
            ORDER BY total DESC """).fetchall()

        return render_template('statistique.html',
            airline=airline,
            airport=airport,
            country=country,
            aircraft=aircraft,
            flight=flight,
            airports=airports,
            airlines=airlines
        )
    @app.route('/requetes')
    def requetes():
        """
        Pre: On récupère de la db airports qui n'ont pas de name et iata_code None et on les tries par name.
        On récupère le selected_airport

        Post: On revoit e nombre de vols par type d'appareil. Pour l'aéroport choisi, ça affiche le nombre de vols par jours de la semaine (lundi, mardi, ...)
        """
        db = get_db()

        airports = db.execute("""
            SELECT iata_code, name FROM airport
            WHERE name IS NOT NULL AND name != 'None' 
            AND iata_code IS NOT NULL ORDER BY name
        """).fetchall()

        selected_airport = request.args.get("airport")

        if not selected_airport:
            selected_airport = None
        
        aircraft_l = 0
        aircraft_m = 0
        aircraft_h = 0
        aircraft_j = 0

        lundi = mardi = mercredi = jeudi = vendredi = samedi = dimanche = 0

        if selected_airport:

            aircraft_l = db.execute("""
                SELECT COUNT(*) FROM flight
                JOIN aircraft ON flight.iata_aircraft = aircraft.iata_aircraft
                WHERE (iata_departure = ? OR iata_arrival = ?)
                AND aircraft.aircraft_type LIKE 'L%'
            """, (selected_airport, selected_airport)).fetchone()[0]

            aircraft_m = db.execute("""
                SELECT COUNT(*) FROM flight
                JOIN aircraft ON flight.iata_aircraft = aircraft.iata_aircraft
                WHERE (iata_departure = ? OR iata_arrival = ?)
                AND aircraft.aircraft_type LIKE 'M%'
            """, (selected_airport, selected_airport)).fetchone()[0]

            aircraft_h = db.execute("""
                SELECT COUNT(*) FROM flight
                JOIN aircraft ON flight.iata_aircraft = aircraft.iata_aircraft
                WHERE (iata_departure = ? OR iata_arrival = ?)
                AND aircraft.aircraft_type LIKE 'H%'
            """, (selected_airport, selected_airport)).fetchone()[0]

            aircraft_j = db.execute("""
                SELECT COUNT(*) FROM flight
                LEFT JOIN aircraft ON flight.iata_aircraft = aircraft.iata_aircraft
                WHERE (iata_departure = ? OR iata_arrival = ?) AND (
                aircraft.aircraft_type LIKE 'J%' OR aircraft.iata_aircraft IS NULL )
                """, (selected_airport, selected_airport)).fetchone()[0]

            days = db.execute("""
                SELECT strftime('%w', flight_date) as day, COUNT(*) 
                FROM flight
                WHERE iata_departure = ? OR iata_arrival = ?
                GROUP BY day
            """, (selected_airport, selected_airport)).fetchall()

            for d in days:
                if d[0] == '1': lundi = d[1]
                elif d[0] == '2': mardi = d[1]
                elif d[0] == '3': mercredi = d[1]
                elif d[0] == '4': jeudi = d[1]
                elif d[0] == '5': vendredi = d[1]
                elif d[0] == '6': samedi = d[1]
                elif d[0] == '0': dimanche = d[1]


        return render_template(
            'requetes.html',
            airports=airports,
            selected_airport=selected_airport,
            aircraft_l=aircraft_l,
            aircraft_m=aircraft_m,
            aircraft_h=aircraft_h,
            aircraft_j=aircraft_j,
            lundi=lundi,
            mardi=mardi,
            mercredi=mercredi,
            jeudi=jeudi,
            vendredi=vendredi,
            samedi=samedi,
            dimanche=dimanche
        )

    @app.route('/calculator')
    def calculator():
        """
        Pre: On utilise la request get() pour récupérer les aéroports ainsi que les coordonnées des aéroports, on récupère les airports avec get_airport_list(). 
        Lat1, Lat2, Lon1, Lon 2 sont des floats

        Post: 
        Si les coordonnées ne sont pas None: on check si elle sont valides (pas de string, uniquement des floats) sinon ValueError. On convertit les coordonnées en float et puis on utilise notre fonction distance().
        Si la selection de airport n'est pas vide alors on parcours si les iata_codes dans la liste récupérée de airports. On verifie le code et puis on renvoit le resultat

        
        """
        airports_list = get_airport_list()
        result = None
        air1 = None
        air2 = None
        lat1 = request.args.get("lat1")
        lon1 = request.args.get("lon1")
        lat2 = request.args.get("lat2")
        lon2 = request.args.get("lon2")
        code1 = request.args.get("airport1")
        code2 = request.args.get("airport2")
        
        if lat1 and lon1 and lat2 and lon2:
            try:
                lat1 = float(lat1)
                lon1 = float(lon1)
                lat2 = float(lat2)
                lon2 = float(lon2)
                result = distance(lat1, lon1, lat2, lon2)

            except ValueError:
                result = "Entrée invalide, veillez insérer un valeur correcte"
        elif code1 and code2:
            for airport in airports_list:
                if airport["iata_code"] == code1:
                    air1 = airport

            for a in airports_list:
                if a["iata_code"] == code2:
                    air2 = a

            if air1 and air2:
                result = distance(air1["latitude_deg"], air1["longitude_deg"],air2["latitude_deg"], air2["longitude_deg"])
        
        return render_template("calculator.html", airports_list=airports_list, result=result)

    @app.route('/emissions')
    def emissions():
        """
        Pre: On récupère les avions de la db ainsi que les aéropots avec get_airport(). On récupère avec get(), les aéroports ainsi que les avions.
        On récupère aussi la distance choisie par l'utilisateur qui est un float sinon ValueError

        Post: On renvoit les emissions dans result ainsi que la list des aéroports et des avions.


        """
        db = get_db()
        airports_list = get_airport_list()
        airplanes = db.execute("""SELECT iata_aircraft, name, aircraft_type FROM aircraft
                               WHERE aircraft_type IS NOT NULL """).fetchall()
        result = None
        air1 = None
        air2 = None
        av1 = None
        distance_choisie = request.args.get("distance_choisie")
        code1 = request.args.get("airport1")
        code2 = request.args.get("airport2")
        airplane_code = request.args.get("airplane")
        
        if distance_choisie and airplane_code:
            try:
                la_distance = float(distance_choisie)
                for avion in airplanes:
                    if avion["iata_aircraft"] == airplane_code:
                        av1 = avion
                if av1["aircraft_type"] == "S":
                    result = emission(la_distance,0)
                elif av1["aircraft_type"] == "M":
                    result = emission(la_distance,1)
                elif av1["aircraft_type"] == "H":
                    result = emission(la_distance,2)
                elif av1["aircraft_type"] == "J":
                    result = emission(la_distance,3)
            except ValueError:
                result = "Entrée invalide, veillez insérer un valeur correcte"
        elif code1 and code2 and airplane_code:
            for airport in airports_list:
                if airport["iata_code"] == code1:
                    air1 = airport
            for a in airports_list:
                if a["iata_code"] == code2:
                    air2 = a
            for avion in airplanes:
                if avion["iata_aircraft"] == airplane_code:
                    av1 = avion

            if air1 and air2 and av1:
                la_distance = distance(air1["latitude_deg"], air1["longitude_deg"],air2["latitude_deg"], air2["longitude_deg"])
                if av1["aircraft_type"] == "S":
                    result = emission(la_distance,0)
                elif av1["aircraft_typinsi que les classes de airporte"] == "M":
                    result = emission(la_distance,1)
                elif av1["aircraft_type"] == "H":
                    result = emission(la_distance,2)
                elif av1["aircraft_type"] == "J":
                    result = emission(la_distance,3)
        return render_template('emissions.html',airports_list=airports_list,airplanes=airplanes, result=result)

    return app