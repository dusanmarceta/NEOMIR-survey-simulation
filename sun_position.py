import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun
from astropy.coordinates import SkyCoord, GeocentricTrueEcliptic
import astropy.units as u
import os

filename = "sun_ra_dec.csv"

if os.path.exists(filename):
    os.remove(filename)

mean_motion = np.sqrt(GM_sun.value / au.value**3)
y2s = 2*np.pi /  mean_motion

N_in_ring =  [127, 147, 165, 180, 192]
separation =  np.deg2rad(np.array([33.5, 40.5, 47.5, 54.5, 61.5]))

# total length of one cycle
cycle_length = sum(N_in_ring)


time_step = 80 # seconds

time_values = np.arange(0, y2s, time_step)

lon_sun = time_values * mean_motion * u.rad
lat_sun = 0 * u.rad

ra_sun = np.zeros_like(time_values)
dec_sun = np.zeros_like(time_values)

for i in range(len(lon_sun)):
    if np.mod(i, 1000) == 0:
        print('sun', i, len(time_values))
    
    coord_ecl = SkyCoord(lon = lon_sun[i], lat = lat_sun, frame=GeocentricTrueEcliptic(equinox='J2000'))

    # Transformacija u ekvatorske (ICRS)
    coord_icrs = coord_ecl.transform_to('icrs')
    
    ra_sun[i] = np.deg2rad(coord_icrs.ra.value)
    dec_sun[i] = np.deg2rad(coord_icrs.dec.value)
    
np.savetxt(
    'sun_ra_dec.csv',
    np.column_stack([ra_sun, dec_sun]),
    delimiter=',',
    header='RA, DEC',
    comments=''   # da ukloni defaultni '#' ispred headera
)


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