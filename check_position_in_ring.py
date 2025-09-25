import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun
from astropy.coordinates import SkyCoord, GeocentricTrueEcliptic
import astropy.units as u
import sqlite3




number_of_visits = 4

N_in_ring =  np.array([127, 147, 165, 180, 192]) * number_of_visits # 4 visits to each field

cycle_length = np.sum(N_in_ring)


    
with open("provera.txt", "w") as f:
    for i in range(10000):
        pos_in_cycle = i % cycle_length

        if pos_in_cycle < N_in_ring[0]: # inner ring
            ring = 0
            pos_in_ring = int(np.mod(pos_in_cycle, N_in_ring[0]/4))

        elif pos_in_cycle < sum(N_in_ring[:2]): # 2nd ring
            ring = 1
            pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:1]), N_in_ring[1]/4))

        elif pos_in_cycle < sum(N_in_ring[:3]): # 3rd ring
            ring = 2
            pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:2]), N_in_ring[2]/4))

        elif pos_in_cycle < sum(N_in_ring[:4]): # 4th ring
            ring = 3
            pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:3]), N_in_ring[3]/4))

        elif pos_in_cycle < sum(N_in_ring): # 5th ring
            ring = 4
            pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:4]), N_in_ring[4]/4))

        # upis u fajl
        print(f"ring = {ring}, position in ring = {pos_in_ring}, position in cycle = {pos_in_cycle}, i = {i}", file=f)

        
