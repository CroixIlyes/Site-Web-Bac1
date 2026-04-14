import os
from flask import Flask, render_template, request, Blueprint
from mobility.emissions import (distance, emission)
from mobility.airport import get_airplanes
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
        return render_template('Ilyes.html')
    @app.route('/Safwene')
    def safwene():
        return render_template('Safwene.html')
    @app.route('/Nada')
    def nada():
        return render_template ('Nada.html')
    @app.route('/Emeline')
    def emeline():
        return render_template ('Emeline.html')
    @app.route('/about')
    def about():
        return render_template('about.html')
    @app.route('/graph')
    def graph():
        return render_template ('graph.html')
    @app.route('/statistique')
    def statistique():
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
                JOIN aircraft ON flight.iata_aircraft = aircraft.iata_aircraft
                WHERE (iata_departure = ? OR iata_arrival = ?)
                AND aircraft.aircraft_type LIKE 'J%'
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
        db = get_db()
        airports_list = get_airport_list()
        airplanes = db.execute("""SELECT iata_aircraft, name, aircraft_type FROM aircraft""").fetchall()
        result = None
        air1 = None
        air2 = None
        av1 = None
        lat1 = request.args.get("lat1")
        lon1 = request.args.get("lon1")
        lat2 = request.args.get("lat2")
        lon2 = request.args.get("lon2")
        code1 = request.args.get("airport1")
        code2 = request.args.get("airport2")
        airplane_code = request.args.get("airplane")
        classe_avion = request.args.get("type_airplane")
        
        if lat1 and lon1 and lat2 and lon2 and classe_avion:
            try:
                lat1 = float(lat1)
                lon1 = float(lon1)
                lat2 = float(lat2)
                lon2 = float(lon2)
                la_distance = distance(lat1, lon1, lat2, lon2)
                if classe_avion == "S":
                    type_airplane = 0
                    result = emission(la_distance,type_airplane)
                elif classe_avion == "M":
                    type_airplane = 1
                    result = emission(la_distance,type_airplane)
                elif classe_avion == "H":
                    type_airplane = 2
                    result = emission(la_distance,type_airplane)
                elif classe_avion == "J":
                    type_airplane = 3
                    result = emission(la_distance,type_airplane)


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
                elif av1["aircraft_type"] == "M":
                    result = emission(la_distance,1)
                elif av1["aircraft_type"] == "H":
                    result = emission(la_distance,2)
                elif av1["aircraft_type"] == "J":
                    result = emission(la_distance,3)
        return render_template('emissions.html',airports_list=airports_list,airplanes=airplanes, result=result)

    return app