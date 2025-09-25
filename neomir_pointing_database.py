import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun
from astropy.coordinates import SkyCoord, GeocentricTrueEcliptic
import astropy.units as u
import sqlite3




catalina_db = 'neomir_pointing_database.db' # pointing database file for Sorcha

N_in_ring =  np.array([127, 147, 165, 180, 192]) * 4 # 4 visits to each field
separation =  np.deg2rad(np.array([33.5, 40.5, 47.5, 54.5, 61.5]))



number_of_visits = 4 


initial_epoch = 60940


mean_motion = np.sqrt(GM_sun.value / au.value**3)
y2s = 2*np.pi /  mean_motion

# total length of one cycle
cycle_length = sum(N_in_ring)


time_step = 80 # seconds

time_values = np.arange(0, y2s, time_step)



ra_sun, dec_sun = np.loadtxt('sun_ra_dec.csv', delimiter = ',', skiprows = 1, unpack = True)

lon_sun = np.zeros_like(ra_sun)
lat_sun = np.zeros_like(ra_sun)

for i in range(len(lon_sun)):
    
    if np.mod(i, 1000) == 0:
        print(f'{i} out of {len(lon_sun)}')
    # Example: RA = 10 deg, Dec = 20 deg
    ra = ra_sun[i] * u.rad
    dec = dec_sun[i] * u.rad

    # Create SkyCoord in ICRS (default for RA, Dec)
    coord_icrs = SkyCoord(ra=ra, dec=dec, frame='icrs')
    
    # Transform to ecliptic coordinates (mean ecliptic of date, true equator and equinox)
    coord_ecl = coord_icrs.transform_to(GeocentricTrueEcliptic())
    
    lon_sun[i] = np.deg2rad(coord_ecl.lon.value)
    lat_sun[i] = np.deg2rad(coord_ecl.lat.value)


np.savetxt(
    'sun_lon_lat.csv',
    np.column_stack([lon_sun, lat_sun]),
    delimiter=',',
    header='lon, lat',
    comments=''   # da ukloni defaultni '#' ispred headera
)
    
#ra_fov = np.zeros_like(time_values)
#dec_fov = np.zeros_like(time_values)
#fov_rotation_angle = np.zeros_like(time_values)
#    
#for i in range(len(time_values)):
#    
#    if np.mod(i, 1000) == 0:
#        print('fov', i, len(time_values))
#    
#    pos_in_cycle = i % cycle_length
#    
#    center = SkyCoord(ra = ra_sun[i]*u.rad, dec = dec_sun[i]*u.rad, frame='icrs')
#    
#    if pos_in_cycle < N_in_ring[0]: # inner ring
#        
#        ring = 0
#        pos_in_ring = pos_in_cycle
#        fov_rotation_angle_ring = np.linspace(0, 2*np.pi, N_in_ring[0], endpoint = False) * u.rad
#        fov_rotation_angle[i] = (fov_rotation_angle_ring[pos_in_ring]).value
#        
#        new_point = center.directional_offset_by(position_angle = fov_rotation_angle_ring[pos_in_ring], separation = separation[ring])
#        ra_fov[i] = np.deg2rad(new_point.ra.value)
#        dec_fov[i] = np.deg2rad(new_point.dec.value)
#
#    elif pos_in_cycle < sum(N_in_ring[:2]): # 2nd ring
#        
#        ring = 1
#        pos_in_ring = pos_in_cycle - sum(N_in_ring[:1])
#        fov_rotation_angle_ring = np.linspace(0, 2*np.pi, N_in_ring[1], endpoint = False) * u.rad
#        fov_rotation_angle[i] = (fov_rotation_angle_ring[pos_in_ring]).value
#        
#        new_point = center.directional_offset_by(position_angle = fov_rotation_angle_ring[pos_in_ring], separation = separation[ring])
#        ra_fov[i] = np.deg2rad(new_point.ra.value)
#        dec_fov[i] = np.deg2rad(new_point.dec.value)
#        
#    elif pos_in_cycle < sum(N_in_ring[:3]): # 3rd ring
#
#        ring = 2
#        pos_in_ring = pos_in_cycle - sum(N_in_ring[:2])
#        fov_rotation_angle_ring = np.linspace(0, 2*np.pi, N_in_ring[2], endpoint = False) * u.rad
#        fov_rotation_angle[i] = (fov_rotation_angle_ring[pos_in_ring]).value
#        
#        new_point = center.directional_offset_by(position_angle = fov_rotation_angle_ring[pos_in_ring], separation = separation[ring])
#        ra_fov[i] = np.deg2rad(new_point.ra.value)
#        dec_fov[i] = np.deg2rad(new_point.dec.value)
#
#    elif pos_in_cycle < sum(N_in_ring[:4]): # 4th ring
#        
#        ring = 3
#        pos_in_ring = pos_in_cycle - sum(N_in_ring[:3])
#        fov_rotation_angle_ring = np.linspace(0, 2*np.pi, N_in_ring[3], endpoint = False) * u.rad
#        fov_rotation_angle[i] = (fov_rotation_angle_ring[pos_in_ring]).value
#        
#        new_point = center.directional_offset_by(position_angle = fov_rotation_angle_ring[pos_in_ring], separation = separation[ring])
#        ra_fov[i] = np.deg2rad(new_point.ra.value)
#        dec_fov[i] = np.deg2rad(new_point.dec.value)
#
#    elif pos_in_cycle < sum(N_in_ring): # 5th ring
#        
#        ring = 4
#        pos_in_ring = pos_in_cycle - sum(N_in_ring[:4])
#        fov_rotation_angle_ring = np.linspace(0, 2*np.pi, N_in_ring[4], endpoint = False) * u.rad
#        fov_rotation_angle[i] = (fov_rotation_angle_ring[pos_in_ring]).value
#        
#        new_point = center.directional_offset_by(position_angle = fov_rotation_angle_ring[pos_in_ring], separation = separation[ring])
#        ra_fov[i] = np.deg2rad(new_point.ra.value)
#        dec_fov[i] = np.deg2rad(new_point.dec.value)
#        
#        
#FOV_IDs = (np.arange(len(ra_fov))).astype(int)
#
## Creating database 
#con = sqlite3.connect(catalina_db)
#cur = con.cursor()
#
## Kreiraj tabelu istog tipa kao 'observations'
#cur.execute('''
#    CREATE TABLE observations (
#        observationId INTEGER,
#        observationStartMJD REAL,
#        visitTime REAL,
#        visitExposureTime,
#        filter TEXT,
#        seeingFwhmGeom REAL,
#        seeingFwhmEff REAL,
#        fiveSigmaDepth REAL,
#        fieldRA REAL,
#        fieldDec REAL,
#        rotSkyPos REAL
#    );
#''')
#
#con.commit()
#
#data = [
#    (int(FOV_IDs[i]), float(initial_epoch + time_values[i]/86400), float(80.), 
#     float(60.), 'g', float(0.), float(0.), float(100.), 
#     float(np.rad2deg(ra_fov[i])), float(np.rad2deg(dec_fov[i])), float(np.rad2deg(fov_rotation_angle[i])))
#    for i in range(len(FOV_IDs))
#]
#
#
#cur.executemany('''
#    INSERT INTO observations (
#        observationId, observationStartMJD, visitTime, visitExposureTime, filter, 
#        seeingFwhmGeom, seeingFwhmEff, fiveSigmaDepth, 
#        fieldRA, fieldDec, rotSkyPos
#    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
#''', data)
#
#con.commit()
#
#con.close()