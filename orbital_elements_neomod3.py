import numpy as np
import matplotlib.pyplot as plt
from astropy.constants import au, GM_sun


H, a, ecc, inc, D  = np.loadtxt('neomod3_output.txt', usecols = (0, 1, 2, 3, 4), unpack = True)



plt.figure(figsize=(16,9))

plt.subplot(2, 2, 1)
plt.hist(a, 100, density=True)
plt.xlabel('a (au)', fontsize=24)

plt.subplot(2, 2, 2)
plt.hist(ecc, 100, density=True)
plt.xlabel('eccentricity', fontsize=24)

plt.subplot(2, 2, 3)
plt.hist(inc, 100, density=True)
plt.xlabel('inclination (deg)', fontsize=24)

plt.subplot(2, 2, 4)
plt.hist(H, 100, density=True)   # pretpostavljam da si hteo H ovde, a ne opet a
plt.xlabel('H', fontsize=24)

# Jedinstveni ylabel
plt.tight_layout()
plt.subplots_adjust(left=0.1)  # malo mesta za zajednički ylabel
plt.figtext(0.04, 0.5, 'pdf', va='center', rotation='vertical', fontsize=24)

plt.show()





