import os
import glob
import numpy as np
import time
import os.path
import sys
from synthetic_population import synthetic_population
from auxiliary_functions import (
    true2ecc, ecc2mean, mean2tp, orb2cart, cart2orb, gal2ecl_cart, 
    absolute_magnitude_asteroid, max_hc_distance_asteroid, run_command,
)
from astropy.constants import au, GM_sun
start = time.time()


orbit_file = 'sorcha/ISOs/ISO_orbit.txt' # for orbital elements
physical_parameter_file = 'sorcha/ISOs/ISO_physical_parameters.txt' # for orbital elements

albedo = 0.05  # albedo of all objects in the population
slope = -2.5  # SFD slope
D_min = 10.  # minimum diameter (m)
D_max = 10000. # maximum diameter (m)
D_ref = 100
v_min = 1e3  #  minimum interstellar velocity of ISOs  
v_max = 2e5  #  maximum interstellar velocity of ISOs  
number_density = 0.1  #  interstellar-number density (for every run - see below)
epoch = 60940 # epoch of orbital elements (set to be the same as the first CSS exposure)

'''
-------------------------------------------------------------------------------
-----------------------        SIMULATION        ------------------------------
-------------------------------------------------------------------------------
'''
# ISO populations parameters
u_Sun, v_Sun, w_Sun = 1e4, 1.1e4, 7e3  # motion of the Sun wrt LSR

sigma = [[1.2e4, 3.1e4, 2.6e4], [1.1e4, 2.3e4, 1.8e4],
         [0.9e4, 1.6e4, 1.5e4]]  # velocity dispersions for 3 stellar populations (O/B, M, G)

vertex_deviation = [np.deg2rad(36), np.deg2rad(7), np.deg2rad(12)]  # vertex deviation for 3 stellar populations

r_model = 23 # Heliocentric distance at which an object with diameter D_max and the given albedo 
# would have apparent magnitude V = V_lim at opposition

population = 0
    
# generating synthetic population of ISOs (in galactic reference frame)
q, e, f, inc, Omega, omega, D = synthetic_population(rm = r_model, n0 = number_density, v_min = v_min, v_max = v_max, 
                                                                u_Sun = u_Sun, v_Sun = v_Sun, w_Sun = w_Sun, 
                                                                sigma_vx=sigma[0][population], 
                                                                sigma_vy=sigma[1][population], 
                                                                sigma_vz=sigma[2][population], 
                                                                vd=vertex_deviation[population], va=0, R_reff=696340000.,
                                                                speed_resolution=100, angle_resolution=90, dr=0.1, 
                                                                d_ref=D_ref, d=[D_min, D_max], alpha=[slope])

# absolute magnitude
H = absolute_magnitude_asteroid(D, albedo)
    
    
selection = e > 1 # just to be sure that all orbits are hyperbolic
q = q[selection]  # perihelion distance (au)
e = e[selection]  # eccentricity
f = f[selection]  # true anomaly (rad)
inc = inc[selection]  # inclination (rad)
Omega = Omega[selection]  # longitude of ascending node (rad)
omega = omega[selection]  # argument of perihelion (rad)
H = H[selection]

E = true2ecc(f, e)  # eccentric anomaly
M = ecc2mean(E, e)  # mean anomaly
tp = mean2tp(M, q/(1-e), epoch)  # time of perihelion passage

# converting to ecliptic frame and writing population file
omega_ecl = np.zeros(len(q))
Omega_ecl = np.zeros(len(q))
inc_ecl = np.zeros(len(q))

# Making files for sorcha simulation

f_orb = open(orbit_file, 'ab')
f_phys = open(physical_parameter_file, 'ab')


# first line
np.savetxt(f_orb, ['ObjID,FORMAT,q,e,inc,node,argPeri,t_p_MJD_TDB,epochMJD_TDB'], fmt='%s')
np.savetxt(f_phys, ['ObjID,H_r,GS,u-r,g-r,i-r,z-r,y-r'], fmt='%s')



for i in range(len(q)):
    
    if np.mod(i, 1000) == 0:
        print(f'{i} out of {len(q)}')
        
    if q[i] < 3:
        
        x, y, z, vx, vy, vz = orb2cart(omega[i], Omega[i], inc[i], e[i], q[i]/(1-e[i])*au.value, E[i], GM_sun.value) # converting orbital elements to cartesian state vector (in galactic frame)
            
        x, y, z = gal2ecl_cart(x,y,z) # converting position vector to ecliptic frame
        vx,vy,vz=gal2ecl_cart(vx,vy,vz) # converting velocity vector to ecliptic frame
        
        # converting back to orbital elements (now ecliptic)
        omega_ecl[i], Omega_ecl[i], inc_ecl[i], e1, a1, E1, nu1 = cart2orb(x, y, z, vx, vy, vz, GM_sun.value)
        
        ISO_name = f'ISO_{i}' # object ID
    
        # writing input file for OIF simulation
        np.savetxt(f_orb, np.column_stack(
            [ISO_name, 'COM', np.round(q[i], 6), np.round(e[i], 6), np.round(np.rad2deg(inc[i]), 3),
             np.round(np.rad2deg(Omega[i]), 3), np.round(np.rad2deg(omega[i]), 3), np.round(tp[i], 6), epoch]), fmt='%s',delimiter=',')
    
        np.savetxt(f_phys,np.column_stack([ISO_name,np.round(H[i], 2),0.15, 0.0, 0.0, 0.0, 0.0, 0.0]),fmt='%s',delimiter=',')

f_orb.close()
f_phys.close()