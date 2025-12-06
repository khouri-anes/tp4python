import numpy as np


T = np.array([
    [20, 22, 25],
    [21, 24, 27],
    [22, 19, 20],
    [28, 25, 29],
    [27, 26, 30],
    [23, 21, 21],
    [25, 20, 26]
])


max_city = T.max(axis=0)
max_day = T.max(axis=1)
max_total = T.max()

print( max_city)
print( max_day)
print( max_total)

cities=['alg','annaba','oran']
day_idx, city_idx = np.unravel_index(T.argmax(), T.shape)
print( day_idx+1, cities[city_idx])

Alger_Oran_max = np.maximum(T[:,0], T[:,2])
print( Alger_Oran_max)



city_avg=np.mean(T,axis=0)
T_with_avg = np.vstack([T, city_avg])
print( T_with_avg)



days_annaba_hottest = np.where((T[:,2] > T[:,0]) & (T[:,2] > T[:,1]))[0] + 1
print( days_annaba_hottest)
