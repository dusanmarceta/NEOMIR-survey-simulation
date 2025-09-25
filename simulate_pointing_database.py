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

'''
Pointing database simulation
'''

ra_sun, dec_sun = np.loadtxt('sun_ra_dec.csv', delimiter = ',', skiprows = 1, unpack = True)
lon_sun, lat_sun = np.loadtxt('sun_lon_lat.csv', delimiter = ',', skiprows = 1, unpack = True)

ra_sun = (ra_sun + np.pi) % (2 * np.pi) - np.pi

r_ring =  np.deg2rad(np.array([30, 37, 44, 51, 58, 65]))
theta = np.linspace(0, 2*np.pi, 500)

h_fov = 3.5
d_fov = 0.85

number_of_points = 25


i_start = 97320
i_stop = 99988
#i_stop = 97321
i_step = 1
ring = 0

i = i_start
while i < i_stop:
    

    
    if i - i_start >= N_in_ring[0] and ring == 0:  
        i = i + 3*N_in_ring[0]
        ring = 1
             
    elif i - i_start >= 4* N_in_ring[0] +  N_in_ring[1] and ring==1:
        i = i + 3*N_in_ring[1]
        ring = 2
        
    elif i - i_start >= 4* N_in_ring[0] +  4 * N_in_ring[1] + N_in_ring[2] and ring==2:
        i = i + 3*N_in_ring[2]
        ring = 3
      
    elif i - i_start >= 4* N_in_ring[0] +  4 * N_in_ring[1] + 4 * N_in_ring[2] +  N_in_ring[3] and ring==3:
        i = i + 3*N_in_ring[3]
        ring = 4

        
    if ring == 0:
        position_in_ring = i % 3244
    elif ring == 1:
        position_in_ring = i % 3244 - 508
    elif ring == 2:
        position_in_ring = i % 3244 - 1096
    elif ring == 3:
        position_in_ring = i % 3244 - 1756
    elif ring == 4:
        position_in_ring = i % 3244 - 2476

#    print(i)
    
    plt.figure(figsize=(10, 7.5))  # širina:visina = 2:1
    plt.plot(np.rad2deg(ra_sun), np.rad2deg(dec_sun), '.', color = 'yellow')
    # centar rotacije
    fov_center_icrs = SkyCoord(ra=ra_fov[i] * u.deg, dec=dec_fov[i] * u.deg, frame=ICRS())

    # transformacija u eklipticki sistem
    fov_center_ecl = fov_center_icrs.transform_to(BarycentricTrueEcliptic())
    
    lon_fov = fov_center_ecl.lon.value
    lat_fov = fov_center_ecl.lat.value
    
    
    xc = lon_fov
    yc = lat_fov
    left_x = []
    left_y = []
    right_x = []
    right_y = []
    
    fov_rotation_angle = rot_step[ring] * position_in_ring
    for j in range(-number_of_points, number_of_points + 1):

#        left_x.append(ra_fov[i] - d_fov  / np.cos(np.deg2rad(dec_fov[i]-d_fov /number_of_points*j)))
#        left_y.append(dec_fov[i] - h_fov /number_of_points*j)
#        
#        right_x.append(ra_fov[i] + d_fov  / np.cos(np.deg2rad(dec_fov[i]-d_fov /number_of_points*j)))
#        right_y.append(dec_fov[i] - h_fov /number_of_points*j)
        # napravi SkyCoord objekat u ICRS
        
        left_x.append(lon_fov - d_fov  / np.cos(np.deg2rad(lat_fov-d_fov /number_of_points*j)))
        left_y.append(lat_fov - h_fov /number_of_points*j)
        
        right_x.append(lon_fov + d_fov  / np.cos(np.deg2rad(lat_fov-d_fov /number_of_points*j)))
        right_y.append(lat_fov - h_fov /number_of_points*j)
        
#    left_x_ecl = np.array(left_x) * u.deg  
#    left_y_ecl = np.array(left_y) * u.deg
#    right_x_ecl = np.array(right_x) * u.deg
#    right_y_ecl = np.array(right_y) * u.deg
#    
#    coord_ecl = SkyCoord(lon=left_x_ecl, lat=left_y_ecl, frame='barycentrictrueecliptic')   
#    coord_icrs = coord_ecl.transform_to(ICRS())
#    left_x = coord_icrs.ra.value
#    left_y = coord_icrs.dec.value
#    
#    coord_ecl = SkyCoord(lon=right_x_ecl, lat=right_y_ecl, frame='barycentrictrueecliptic')   
#    coord_icrs = coord_ecl.transform_to(ICRS())
#    right_x = coord_icrs.ra.value
#    right_y = coord_icrs.dec.value
      
    for r in r_ring:
        
        lat = np.arcsin(np.sin(lat_sun[i])*np.cos(r) + np.cos(lat_sun[i])*np.sin(r)*np.cos(theta))
        lon  = lon_sun[i] + np.arctan2(np.sin(theta)*np.sin(r)*np.cos(lat_sun[i]),
                               np.cos(r) - np.sin(lat_sun[i])*np.sin(lat_sun[i]))
        
        lon = lon * u.rad
        lat = lat * u.rad
        
        coord_ecl = SkyCoord(lon=lon, lat=lat, frame='barycentrictrueecliptic')
        
        coord_icrs = coord_ecl.transform_to(ICRS())

        # dobijanje RA i Dec
        ra = coord_icrs.ra.value
        dec = coord_icrs.dec.value
    
#        dec = np.arcsin(np.sin(dec_sun[i])*np.cos(r) + np.cos(dec_sun[i])*np.sin(r)*np.cos(theta))
#        ra  = ra_sun[i] + np.arctan2(np.sin(theta)*np.sin(r)*np.cos(dec_sun[i]),
#                               np.cos(r) - np.sin(dec_sun[i])*np.sin(dec))
#        
        plt.plot(ra, dec, linewidth = 0.25, color = 'k', linestyle = '--')
        
    left_x = np.array(left_x)
    left_y = np.array(left_y)
    right_x = np.array(right_x)
    right_y = np.array(right_y)
    fov_rotation_angle = -rot_step[ring] * position_in_ring
    
    # rotacija leva strana
    left_x_rot = xc + (left_x - xc) * np.cos(fov_rotation_angle) - (left_y - yc) * np.sin(fov_rotation_angle)
    left_y_rot = yc + (left_x - xc) * np.sin(fov_rotation_angle) + (left_y - yc) * np.cos(fov_rotation_angle)

    # rotacija desna strana
    right_x_rot = xc + (right_x - xc) * np.cos(fov_rotation_angle) - (right_y - yc) * np.sin(fov_rotation_angle)
    right_y_rot = yc + (right_x - xc) * np.sin(fov_rotation_angle) + (right_y - yc) * np.cos(fov_rotation_angle)
    
    left_x_ecl = np.array(left_x_rot) * u.deg  
    left_y_ecl = np.array(left_y_rot) * u.deg
    right_x_ecl = np.array(right_x_rot) * u.deg
    right_y_ecl = np.array(right_y_rot) * u.deg
    
    coord_ecl = SkyCoord(lon=left_x_ecl, lat=left_y_ecl, frame='barycentrictrueecliptic')   
    coord_icrs = coord_ecl.transform_to(ICRS())
    left_x_rot = coord_icrs.ra.value
    left_y_rot = coord_icrs.dec.value
    
    coord_ecl = SkyCoord(lon=right_x_ecl, lat=right_y_ecl, frame='barycentrictrueecliptic')   
    coord_icrs = coord_ecl.transform_to(ICRS())
    right_x_rot = coord_icrs.ra.value
    right_y_rot = coord_icrs.dec.value
    
    
    
#    if i == 0:
#
#        plt.plot(left_x_rot, left_y_rot, 'r', linewidth = 0.5, label = 'NEOMIR FOVs')
#        plt.plot(right_x_rot, right_y_rot, 'r', linewidth = 0.5)
#        plt.plot([left_x_rot[0], right_x_rot[0]], [left_y_rot[0], right_y_rot[0]], 'r', linewidth = 0.5)
#        plt.plot([left_x_rot[-1], right_x_rot[-1]], [left_y_rot[-1], right_y_rot[-1]], 'r', linewidth = 0.5)
#        
#        
#    else:
        
#    plt.plot(left_x_rot, left_y_rot, 'r', linewidth = 0.5)
#    plt.plot(right_x_rot, right_y_rot, 'r', linewidth = 0.5)
#    plt.plot([left_x_rot[0], right_x_rot[0]], [left_y_rot[0], right_y_rot[0]], 'r', linewidth = 0.5)
#    plt.plot([left_x_rot[-1], right_x_rot[-1]], [left_y_rot[-1], right_y_rot[-1]], 'r', linewidth = 0.5)
    
    polygon_x = np.concatenate([left_x_rot, right_x_rot[::-1]])
    polygon_y = np.concatenate([left_y_rot, right_y_rot[::-1]])
    
    # plotuj fill
    plt.fill(polygon_x, polygon_y, color='red')  # alpha = providnost
        
    plt.plot(np.rad2deg(ra_sun[i]), np.rad2deg(dec_sun[i]), 'o', markersize = 30, color = 'yellow', markerfacecolor = 'yellow')
    
    plt.axis('equal')
    plt.xlim([0, 180])
    plt.ylim([-45, 90])
    plt.xticks(np.arange(0, 210, 30), fontsize = 12)
    plt.yticks(np.arange(-45, 105, 15), fontsize = 12)
    
#    plt.xticks(np.arange(-180, 210, 30), fontsize = 12)
#    plt.yticks(np.arange(-90, 120, 30), fontsize = 12)
    plt.xlabel('RA (deg)', fontsize = 16)
    plt.ylabel('DEC (deg)', fontsize = 16)
    plt.grid()
    
#    plt.savefig(f"animation/plot_{i}.jpg", dpi=300, bbox_inches='tight')
    
    plt.savefig(f'animation/plot_{i}.png', dpi=300, bbox_inches='tight')
    
    

    # ne pozivamo plt.show(), tako da se plot ne prikazuje
    plt.close()  # zatvara figuru da ne zauzima memoriju

#    print(i, jump, xc, ra_fov[i])
    i = i + i_step
#    break
    
    



#
#
## Kreiraj novu bazu
#con = sqlite3.connect('catalina_sorcha.db')
#cur = con.cursor()
#
## Kreiraj tabelu istog tipa kao 'observations'
#cur.execute('''
#    CREATE TABLE observations (
#        observationId INTEGER,
#        observationStartMJD REAL,
#        visitTime REAL,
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
#    (1, 60000.0, 33.0, 'r', 0.7, 0.6, 24.0, 180.0, -30.0, 45.0),
#    (2, 60001.0, 34.0, 'g', 0.8, 0.7, 24.5, 181.0, -31.0, 46.0)
#]
#
#cur.executemany('''
#    INSERT INTO observations (
#        observationId, observationStartMJD, visitTime, filter, 
#        seeingFwhmGeom, seeingFwhmEff, fiveSigmaDepth, 
#        fieldRA, fieldDec, rotSkyPos
#    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
#''', data)
#
#con.commit()
#
#con.close()