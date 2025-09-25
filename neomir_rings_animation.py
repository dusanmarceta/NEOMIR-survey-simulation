import sqlite3
import numpy as np
import matplotlib.pyplot as plt



ra_sun, dec_sun = np.loadtxt('sun_ra_dec.csv', delimiter = ',', skiprows = 1, unpack = True)


ra_sun = (ra_sun + np.pi) % (2 * np.pi) - np.pi

r_ring =  np.deg2rad(np.array([30, 37, 44, 51, 58, 65]))
theta = np.linspace(0, 2*np.pi, 500)

step = 500

br = 0

for i in range(0, len(ra_sun), step):
    
    plt.figure(figsize=(10, 5))  # širina:visina = 2:1
    plt.plot(np.rad2deg(ra_sun), np.rad2deg(dec_sun), '.', color = 'yellow')
      
    for r in r_ring:
    
        dec = np.arcsin(np.sin(dec_sun[i])*np.cos(r) + np.cos(dec_sun[i])*np.sin(r)*np.cos(theta))
        ra  = ra_sun[i] + np.arctan2(np.sin(theta)*np.sin(r)*np.cos(dec_sun[i]),
                               np.cos(r) - np.sin(dec_sun[i])*np.sin(dec))
        
        ra = (ra + np.pi) % (2 * np.pi) - np.pi
        
#        plt.plot(np.rad2deg(ra), np.rad2deg(dec), linewidth = 1, color = 'k', linestyle = '--')
        
        plt.plot(np.rad2deg(ra), np.rad2deg(dec), 'ok', markersize = 0.3, markerfacecolor = 'k')
        
    plt.plot(np.rad2deg(ra_sun[i]), np.rad2deg(dec_sun[i]), 'o', markersize = 30, color = 'yellow', markerfacecolor = 'yellow')
    
    plt.axis('equal')
    plt.xlim([-180, 180])
    plt.ylim([-90, 90])
    
    plt.xticks(np.arange(-180, 210, 30), fontsize = 12)
    plt.yticks(np.arange(-90, 120, 30), fontsize = 12)
    plt.xlabel('RA (deg)', fontsize = 16)
    plt.ylabel('DEC (deg)', fontsize = 16)
    plt.grid()
    
#    plt.savefig(f"animation/plot_{i}.jpg", dpi=300, bbox_inches='tight')
    
    plt.savefig(f'animation/rings/rings_{br}.png', dpi=300, bbox_inches='tight')
    
    

    # ne pozivamo plt.show(), tako da se plot ne prikazuje
    plt.close()  # zatvara figuru da ne zauzima memoriju

    br = br + 1
    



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