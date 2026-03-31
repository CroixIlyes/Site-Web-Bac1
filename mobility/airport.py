from flask import (
      Flask,Blueprint, render_template
)
from mobility.models.airport import (get_airports, get_airport_list)
from mobility.models.airplane import (get_airplane_classes,get_airplanes)
bp = Blueprint('airport', __name__)
app = Flask(__name__)

# Define the routes code
@bp.route('/')
def airport_list():
    airports_list = get_airport_list()
    return render_template("airports.html", airports_list=airports_list)

#@bp.route('/calculator')
#def airport_list_in_calc():
 #   airports = get_airports()
  #  return render_template("calculator.html", airports=airports)
