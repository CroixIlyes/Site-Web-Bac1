import os
from flask import Flask, render_template, request
from mobility.emissions import (distance, emission)
from mobility.airport import get_airports
from mobility.airport import (get_airplane_classes, get_airplanes)


def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    if test_config:
        app.config.from_mapping(test_config)
    else:
        app.config.from_mapping(
            SECRET_KEY='dev',
            DATABASE=os.path.join(app.root_path, 'poudlard.sqlite'),
        )

    from . import airport
    app.register_blueprint(airport.bp)

    app.add_url_rule('/', endpoint='index')

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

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
    @app.route('/calculator')
    def calculator():
        airports = get_airports()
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
            for airport in airports:
                if airport["iata_code"] == code1:
                    air1 = airport

            for a in airports:
                if a["iata_code"] == code2:
                    air2 = a

            if air1 and air2:
                result = distance(
                air1["latitude_deg"], air1["longitude_deg"],
                air2["latitude_deg"], air2["longitude_deg"]
            )
        
        return render_template("calculator.html", airports=airports, result=result)
    @app.route('/emissions')
    def emissions():
        airports = get_airports()
        airplanes = get_airplanes()
        classes = get_airplane_classes()
        result = None
        air1 = None
        air2 = None
        lat1 = request.args.get("lat1")
        lon1 = request.args.get("lon1")
        lat2 = request.args.get("lat2")
        lon2 = request.args.get("lon2")
        code1 = request.args.get("airport1")
        code2 = request.args.get("airport2")
        type_airplane = request.args.get("type_airplane")
        airplane = request.args.get("airplane")
        
        if lat1 and lon1 and lat2 and lon2:
            try:
                lat1 = float(lat1)
                lon1 = float(lon1)
                lat2 = float(lat2)
                lon2 = float(lon2)
                la_distance = distance(lat1, lon1, lat2, lon2)
                result = emission(distance)

            except ValueError:
                result = "Entrée invalide, veillez insérer un valeur correcte"
        elif code1 and code2:
            for airport in airports:
                if airport["iata_code"] == code1:
                    air1 = airport

            for a in airports:
                if a["iata_code"] == code2:
                    air2 = a

            if air1 and air2:
                la_distance = distance(
                air1["latitude_deg"], air1["longitude_deg"],
                air2["latitude_deg"], air2["longitude_deg"]
            )
        
        return render_template('emissions.html',airports=airports, result=result)

    return app
