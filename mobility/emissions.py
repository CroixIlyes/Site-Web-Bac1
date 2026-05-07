from enum import Enum
import math
from decimal import Decimal

class AirCraft(Enum):
    L = 0
    M = 1
    H = 2
    J = 3

def distance(lat_from: Decimal, long_from: Decimal,  lat_to: Decimal, long_to: Decimal):
    # transformation de radians
    try:
        lat_from = math.radians(lat_from)
        long_from = math.radians(long_from)
        lat_to = math.radians(lat_to)
        long_to = math.radians(long_to)
    except:
        return 0

    r = 6378 #KM
    d = r*(math.acos(math.sin(lat_from)*math.sin(lat_to)+math.cos(lat_from)*math.cos(lat_to)*(math.cos(long_from-long_to))))
    return d

def emission(distance: Decimal, aircraft: AirCraft):
    c = 0        # Carburant utilise par type d'avion
    if aircraft == 0:
        c = 1         # avion type : light
    
    elif aircraft == 1:
        c = 2.5       # avion type : medium
    
    elif aircraft == 2:
        c = 5         # avion type : Heavy
    
    elif aircraft == 3:
        c = 12        # avion type : Jumbo  
        
    d = distance / 800        #duree du trajet
    result = c*d*3.15*2
    return result