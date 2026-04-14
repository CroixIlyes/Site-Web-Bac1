from flask import (
      Flask,Blueprint, render_template
)
from mobility.models.airport import get_airport_list
bp = Blueprint('airport', __name__)
app = Flask(__name__)

# Define the routes code
@bp.route('/')
def airport_list():
    airports_list = get_airport_list()
    return render_template("airports.html", airports_list=airports_list)
