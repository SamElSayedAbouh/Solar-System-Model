import skyfield; from skyfield.api import load; import time; import numpy as np; import settings; from datetime import timedelta; import ui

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






for i in range(len(PlanetData)):
    print(i)





def PosUpdate ():
    global s
    s = s +10
    t = ts.now() + s
    if ui.update:

        for i in range(len(PlanetData)):
           # PlanetVel[i] = (PlanetData[i]).at(t).velocity.au
            PlanetPos[i] = (PlanetData[i]).at(t).position.au
            





        

