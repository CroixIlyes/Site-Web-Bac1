from flask import (
      Flask,Blueprint, render_template, request
)
from mobility.models.airport import get_airports
from mobility.emissions import (distance)

bp = Blueprint('airport', __name__)
app = Flask(__name__)

# Define the routes code
@bp.route('/')
def airport_list():
    airports = get_airports()
    return render_template("airports.html", airports=airports)

#@bp.route('/calculator')
#def airport_list_in_calc():
 #   airports = get_airports()
  #  return render_template("calculator.html", airports=airports)

@bp.route("/calculator")
def calculator():
    airports = get_airports()
    result = None

    code1 = request.args.get("airport1")
    code2 = request.args.get("airport2")

    if code1 and code2:
        a1 = next(a for a in airports if a['iata_name'] == code1)
        a2 = next(a for a in airports if a['iata_name'] == code2)

        result = distance(
            a1["lat_from"], a1["long_from"],
            a2["lat_to"], a2["long_to"]
        )

    return render_template("calculator.html", airports=airports, result=result)