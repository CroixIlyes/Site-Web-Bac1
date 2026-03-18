import os
from flask import Flask, render_template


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

    # a simple page that says hello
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
        return render_template('calculator.html')
    @app.route('/emissions')
    def emissions():
        return render_template('emissions.html')

    return app
