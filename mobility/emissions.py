from enum import Enum
import math
from decimal import Decimal

def distance(lat_from: Decimal, long_from: Decimal,  lat_to: Decimal, long_to: Decimal):
    # transformation de radians
    lat_from = math.radians(lat_from)
    long_from = math.radians(long_from)
    lat_to = math.radians(lat_to)
    long_to = math.radians(long_to)

    R = 6378 #KM
    D = R*(math.acos(math.sin(lat_from)*math.sin(lat_to)+math.cos(lat_from)*math.cos(lat_to)*(math.cos(long_from-long_to))))
    return D