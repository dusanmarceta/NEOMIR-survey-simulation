import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun
from astropy.coordinates import SkyCoord, GeocentricTrueEcliptic, ICRS

import astropy.units as u
import sqlite3




catalina_db = 'neomir_pointing_database.db' # pointing database file for Sorcha

N_in_ring =  np.array([127, 147, 165, 180, 192]) * 4 # 4 visits to each field
separation =  np.deg2rad(np.array([33.5, 40.5, 47.5, 54.5, 61.5]))

rot_step = 8 * np.pi / N_in_ring
h_fov = 0.12217304763960307 # in rad


number_of_visits = 4 


initial_epoch = 61119


mean_motion = np.sqrt(GM_sun.value / au.value**3)
y2s = 2*np.pi /  mean_motion

# total length of one cycle
cycle_length = sum(N_in_ring)


time_step = 80 # seconds

time_values = np.arange(0, y2s, time_step)



ra_sun, dec_sun = np.loadtxt('sun_ra_dec.csv', delimiter = ',', skiprows = 1, unpack = True)

lon_sun, lat_sun = np.loadtxt('sun_lon_lat.csv', delimiter = ',', skiprows = 1, unpack = True)


    
ra_fov = np.zeros_like(time_values)
dec_fov = np.zeros_like(time_values)

lon_fov = np.zeros_like(time_values)
lat_fov = np.zeros_like(time_values)
lon_fov_upper = np.zeros_like(time_values)
lat_fov_upper = np.zeros_like(time_values)
ra_fov_upper = np.zeros_like(time_values)
dec_fov_upper = np.zeros_like(time_values)


fov_rotation_angle = np.zeros_like(time_values)
    
for i in range(len(time_values)):
#for i in range(500):
    
    if np.mod(i, 1000) == 0:
        print('fov', i, len(time_values))
    
    pos_in_cycle = i % cycle_length
    
    center = SkyCoord(ra = ra_sun[i]*u.rad, dec = dec_sun[i]*u.rad, frame='icrs')
    center_ecl = SkyCoord(lon=lon_sun[i]*u.rad, lat=lat_sun[i]*u.rad,
                 frame=GeocentricTrueEcliptic(equinox="J2000"))
    
    
    
    if pos_in_cycle < N_in_ring[0]: # inner ring
        
        ring = 0
        pos_in_ring = int(np.mod(pos_in_cycle, N_in_ring[0]/4))

        fov_rotation_angle = rot_step[ring] * pos_in_ring * u.rad

        fov_center_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring])
        fov_upper_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring] + h_fov/2)
        
        fov_center_icrs = fov_center_ecl.transform_to(ICRS())
        fov_upper_icrs = fov_upper_ecl.transform_to(ICRS())
        
        ra_center  = fov_center_icrs.ra.to(u.rad)
        dec_center = fov_center_icrs.dec.to(u.rad)
        ra_upper  = fov_upper_icrs.ra.to(u.rad)
        dec_upper = fov_upper_icrs.dec.to(u.rad)
        
#        lon_center = fov_center_ecl.lon.to(u.rad)
#        lat_center = fov_center_ecl.lat.to(u.rad)
#        
#        lon_upper = fov_upper_ecl.lon.to(u.rad)
#        lat_upper = fov_upper_ecl.lat.to(u.rad)


        
    elif pos_in_cycle < sum(N_in_ring[:2]): # 2nd ring
        
        ring = 1
        pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:1]), N_in_ring[1]/4))

        fov_rotation_angle = rot_step[ring] * pos_in_ring * u.rad

        fov_center_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring])
        fov_upper_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring] + h_fov/2)
        
        fov_center_icrs = fov_center_ecl.transform_to(ICRS())
        fov_upper_icrs = fov_upper_ecl.transform_to(ICRS())
        
        ra_center  = fov_center_icrs.ra.to(u.rad)
        dec_center = fov_center_icrs.dec.to(u.rad)
        ra_upper  = fov_upper_icrs.ra.to(u.rad)
        dec_upper = fov_upper_icrs.dec.to(u.rad)
        
    elif pos_in_cycle < sum(N_in_ring[:3]): # 3rd ring

        ring = 2
        pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:2]), N_in_ring[2]/4))

        fov_rotation_angle = rot_step[ring] * pos_in_ring * u.rad

        fov_center_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring])
        fov_upper_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring] + h_fov/2)
        
        fov_center_icrs = fov_center_ecl.transform_to(ICRS())
        fov_upper_icrs = fov_upper_ecl.transform_to(ICRS())
        
        ra_center  = fov_center_icrs.ra.to(u.rad)
        dec_center = fov_center_icrs.dec.to(u.rad)
        ra_upper  = fov_upper_icrs.ra.to(u.rad)
        dec_upper = fov_upper_icrs.dec.to(u.rad)

    elif pos_in_cycle < sum(N_in_ring[:4]): # 4th ring
        
        ring = 3
        pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:3]), N_in_ring[3]/4))

        fov_rotation_angle = rot_step[ring] * pos_in_ring * u.rad

        fov_center_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring])
        fov_upper_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring] + h_fov/2)
        
        fov_center_icrs = fov_center_ecl.transform_to(ICRS())
        fov_upper_icrs = fov_upper_ecl.transform_to(ICRS())
        
        ra_center  = fov_center_icrs.ra.to(u.rad)
        dec_center = fov_center_icrs.dec.to(u.rad)
        ra_upper  = fov_upper_icrs.ra.to(u.rad)
        dec_upper = fov_upper_icrs.dec.to(u.rad)

    elif pos_in_cycle < sum(N_in_ring): # 5th ring
        
        ring = 4
        pos_in_ring = int(np.mod(pos_in_cycle - sum(N_in_ring[:4]), N_in_ring[4]/4))

        fov_rotation_angle = rot_step[ring] * pos_in_ring * u.rad

        fov_center_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring])
        fov_upper_ecl = center_ecl.directional_offset_by(position_angle = fov_rotation_angle, separation = separation[ring] + h_fov/2)
        
        fov_center_icrs = fov_center_ecl.transform_to(ICRS())
        fov_upper_icrs = fov_upper_ecl.transform_to(ICRS())
        
        ra_center  = fov_center_icrs.ra.to(u.rad)
        dec_center = fov_center_icrs.dec.to(u.rad)
        ra_upper  = fov_upper_icrs.ra.to(u.rad)
        dec_upper = fov_upper_icrs.dec.to(u.rad)
        
    ra_fov[i] = ra_center.value
    dec_fov[i] = dec_center.value
    ra_fov_upper[i] = ra_upper.value
    dec_fov_upper[i] = dec_upper.value
    
#    lon_fov[i] = lon_center.value
#    lat_fov[i] = lat_center.value
#    lon_fov_upper[i] = lon_upper.value
#    lat_fov_upper[i] = lat_upper.value
        
     
delta_ra = ra_fov_upper - ra_fov
delta_dec = dec_fov_upper - dec_fov

rotation_angle = np.arctan2(delta_dec, delta_ra)
FOV_IDs = (np.arange(len(ra_fov))).astype(int)

# Creating database 
con = sqlite3.connect(catalina_db)
cur = con.cursor()

# Kreiraj tabelu istog tipa kao 'observations'
cur.execute('''
    CREATE TABLE observations (
        observationId INTEGER,
        observationStartMJD REAL,
        visitTime REAL,
        visitExposureTime,
        filter TEXT,
        seeingFwhmGeom REAL,
        seeingFwhmEff REAL,
        fiveSigmaDepth REAL,
        fieldRA REAL,
        fieldDec REAL,
        rotSkyPos REAL
    );
''')

con.commit()

data = [
    (int(FOV_IDs[i]), float(initial_epoch + time_values[i]/86400), float(80.), 
     float(60.), 'g', float(0.), float(0.), float(100.), 
     float(np.rad2deg(ra_fov[i])), float(np.rad2deg(dec_fov[i])), float(np.rad2deg(rotation_angle[i])))
    for i in range(len(FOV_IDs))
]


cur.executemany('''
    INSERT INTO observations (
        observationId, observationStartMJD, visitTime, visitExposureTime, filter, 
        seeingFwhmGeom, seeingFwhmEff, fiveSigmaDepth, 
        fieldRA, fieldDec, rotSkyPos
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
''', data)

con.commit()

con.close()