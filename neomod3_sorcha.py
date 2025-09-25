import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun
import os

initial_epoch = 60940

orbit_file = 'sorcha/neomod_orbit.txt' # for orbital elements
physical_parameter_file = 'sorcha/neomod_physical_parameters.txt' # for orbital elements

if os.path.exists(orbit_file):
    os.remove(orbit_file)
    
if os.path.exists(physical_parameter_file):
    os.remove(physical_parameter_file)
    
H, a, ecc, inc, D  = np.loadtxt('neomod3_output.txt', usecols = (0, 1, 2, 3, 4), unpack = True)
q = a * (1 - ecc)
omega = np.random.random(len(q)) * 360
Omega = np.random.random(len(q)) * 360

M = np.random.random(len(q)) * 2 * np.pi
mean_motion = np.sqrt(GM_sun.value / (a * au.value)**3)

tp = initial_epoch + (M/mean_motion/86400)

f_orb = open(orbit_file, 'ab')
f_phys = open(physical_parameter_file, 'ab')

# first line
np.savetxt(f_orb, ['ObjID,FORMAT,q,e,inc,node,argPeri,t_p_MJD_TDB,epochMJD_TDB'], fmt='%s')
np.savetxt(f_phys, ['ObjID,H_r,GS,u-r,g-r,i-r,z-r,y-r'], fmt='%s')

for i in range(len(q)):
    
    if np.mod(i, 1000)==0:
        print(f'{i} out of {len(q)}')
   
    NEO_name = f'NEO_{i}' # object ID

    # writing input file for OIF simulation
    np.savetxt(f_orb, np.column_stack(
        [NEO_name, 'COM', np.round(q[i], 6), np.round(ecc[i], 6), np.round(np.rad2deg(inc[i]), 3),
         np.round(np.rad2deg(Omega[i]), 3), np.round(np.rad2deg(omega[i]), 3), np.round(tp[i], 6), initial_epoch]), fmt='%s',delimiter=',')

    np.savetxt(f_phys,np.column_stack([NEO_name,np.round(H[i], 2),0.15, 0.0, 0.0, 0.0, 0.0, 0.0]),fmt='%s',delimiter=',')

f_orb.close()
f_phys.close()