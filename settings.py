from vpython import *
import numpy as np


# while True:
#     rate(60)

PlanetRaRp = np.array([[[-0.11028281, -0.40462035, -0.20472091], [0.07899937, 0.26548174, 0.13363456]],
[[ 0.47837444, -0.48870395, -0.25017058], [-0.47719782,  0.4778469,   0.24521059]],
[[ 0.23444257, -0.90769074, -0.39346522], [-0.22077707,  0.87915978,  0.38109832]],
[[-1.52370484,  0.59607612,  0.31449833], [ 1.26624682, -0.48761114, -0.25780544]],
[[-5.28642609, -1.27435062, -0.41753273], [4.79627015, 1.17295712, 0.38601592]],
[[ 0.23009008, -9.27910104, -3.84324916], [-0.35471813,  8.32025554,  3.45199785]],
[[19.86627964, -2.68245033, -1.45546233], [-18.00805366,   2.79244868,   1.47752466]],
[[-23.22868295, -18.25804773,  -6.89475923], [23.48163261, 17.18807013, 6.45051423]]])

EllipseData = []

for i in range (len(PlanetRaRp)):
    templst = []
    path = paths.ellipse(width = (np.linalg.norm(PlanetRaRp[i,0]) + np.linalg.norm(PlanetRaRp[i,1]))/2 , 
                         height = sqrt(np.linalg.norm(PlanetRaRp[i,0]) * np.linalg.norm(PlanetRaRp[i,1])))
    
    for j in range(len(path)):
        templst.append(path[j])
    EllipseData.append(templst)
print(EllipseData)
