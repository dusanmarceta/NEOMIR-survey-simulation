import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun
from astropy.coordinates import SkyCoord, GeocentricTrueEcliptic
import astropy.units as u
import sqlite3




database = 'neomir_pointing_database.db' # pointing database file for Sorcha



# otvori konekciju na .db fajl
conn = sqlite3.connect(database)
cur = conn.cursor()

cur.execute("""
    UPDATE observations
    SET fiveSigmaDepth = 24
""")

# sačuvaj promene
conn.commit()
conn.close()