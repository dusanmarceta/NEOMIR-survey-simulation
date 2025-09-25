import sqlite3
import numpy as np
import matplotlib.pyplot as plt
import astropy.units as u
from astropy.coordinates import SkyCoord, GeocentricTrueEcliptic, ICRS, BarycentricTrueEcliptic

#dbfile = 'baseline_v2.0_1yr.db'

dbfile = 'neomir_pointing_database.db'

N_in_ring =  np.array([127, 147, 165, 180, 192])
rot_step = 2 * np.pi / N_in_ring
con = sqlite3.connect(dbfile)
cur = con.cursor()

# Prikaz svih tabela u bazi
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cur.fetchall()
print("Tabele u bazi podataka:")
for table in tables:
    print(table[0])

# Ako želiš da vidiš kolone u konkretnoj tabeli, npr. 'observations':
table_name = 'observations'
cur.execute(f"PRAGMA table_info({table_name});")
columns = cur.fetchall()
print(f"\nKolone u tabeli '{table_name}':")
for col in columns:
    print(f"{col[1]} ({col[2]})")


cur.execute("SELECT fieldRA FROM observations;")
results = cur.fetchall()
ra_fov = (np.array(results)).flatten()

cur.execute("SELECT fieldDec FROM observations;")
results = cur.fetchall()
dec_fov = (np.array(results)).flatten()


cur.execute("SELECT rotSkyPos FROM observations;")
results = cur.fetchall()
rot_fov = np.deg2rad((np.array(results)).flatten()) + np.pi/2 # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

ra_fov = (ra_fov + 180) % (360) - 180
