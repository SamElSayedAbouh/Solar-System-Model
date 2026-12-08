from math import sqrt; import skyfield; from skyfield.api import load; import time; import numpy as np; import settings; from datetime import timedelta; import ui; from vpython import paths

ts = load.timescale() 

planets = load("de440.bsp") #loads the jpl file


PlanetPos = np.zeros((9,3))
PlanetVel = np.zeros((9,3)) #creates two null arrays for the planet positions and velocities
PlanetRpRa = np.zeros((9,2,3)) #creates a null array for the planet RA and Dec

mercury = planets["MERCURY BARYCENTER"]
venus = planets["VENUS BARYCENTER"]
earth = planets["EARTH BARYCENTER"]
mars = planets["MARS BARYCENTER"]
jupiter = planets["JUPITER BARYCENTER"]
saturn = planets["SATURN BARYCENTER"]
uranus = planets["URANUS BARYCENTER"]
neptune = planets["NEPTUNE BARYCENTER"]
sun = planets["SUN"] #creates variables for each planet pulling its infromation from the jpl file

PlanetData = [mercury, venus, earth, mars, jupiter, saturn, uranus, neptune, sun] #list to loop
OrbitalTime = [88, 225, 365, 687, 4333, 10759, 30687, 60190] #orbital times in days for each planet
s=0




## it is hashed out as it is computationally inefficnet. the array below are the results. I will work on efficency soon
# t = ts.now()
# for i in range (len(PlanetData)): #loop to gather the perihilion adn aphelion of each planet relative to the sun
#     a = OrbitalTime[i-1]
#     l = np.empty((0,3))
#     for j in range(a):
#         b = t + j
#         PlanetPos[i] = (PlanetData[i]-sun).at(b).position.au
#         l = np.vstack([l, PlanetPos[i]])
#     idxmax = np.argmax((np.linalg.norm(l, axis=1)))
#     idxmin = np.argmin((np.linalg.norm(l, axis=1)))
#     print(l[idxmax], l[idxmin])
 
        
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




def PosUpdate ():
    #global s
    #s = s +10
    t = ts.now() #+ s
    if ui.update:

        for i in range(len(PlanetData)):
           # PlanetVel[i] = (PlanetData[i]).at(t).velocity.au
            PlanetPos[i] = (PlanetData[i]).at(t).position.au
            





        

