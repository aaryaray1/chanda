"""B12 post hoc: line-of-sight decomposition of J1809-2332 and J1813-1246 on J1709-4429, J1907+0602 and their normal (Doppler-systematic argument)."""
import numpy as np
def n(ra, de):
    ra, de = np.radians(ra), np.radians(de); return np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)])
a, b, c, d = n(257.428033, -44.485622), n(286.97808, 6.03803), n(272.45937, -23.53963), n(273.34904, -12.7664)
A = np.vstack([a, b, np.cross(a, b) / np.linalg.norm(np.cross(a, b))]).T
print("J1809 =", np.round(np.linalg.solve(A, c), 3), " J1813 =", np.round(np.linalg.solve(A, d), 3))
