import main; import ui; import settings; from vpython import *; 

scene.width = 1920   # Default is 640
scene.height = 1080   # Default is 400
mercury = sphere(pos=vector(*main.PlanetPos[0]), radius=(2000*1.6308e-5), color=color.red)
venus = sphere(pos=vector(*main.PlanetPos[1]), radius=(2000*4.0453e-5), color=color.blue)
earth = sphere(pos=vector(*main.PlanetPos[2]), radius=(2000*4.2588e-5), color=color.green)
mars = sphere(pos=vector(*main.PlanetPos[3]), radius=(2000*2.2657e-5), color=color.purple)
jupiter = sphere(pos=vector(*main.PlanetPos[4]), radius=(2*100*4.6733e-4), color=color.red)
saturn = sphere(pos=vector(*main.PlanetPos[5]), radius=(200*3.8926e-4), color=color.white)
uranus = sphere(pos=vector(*main.PlanetPos[6]), radius=(800*1.6953e-4), color=color.blue)
neptune = sphere(pos=vector(*main.PlanetPos[7]), radius=(1500*1.6459e-4), color=color.red)
sun = sphere(pos=vector(*main.PlanetPos[8]), radius=(10*4.6505e-3), color=color.yellow)


el =  curve(pos=(main.EllipseData[1]), color=color.yellow, radius = 0.05)

scene.camera.follow(None)

PlanetVar = [mercury, venus, earth, mars, jupiter, saturn, uranus, neptune, sun] #create a update thing and move this and the main.planet pos into it

ui.update


while True:

    main.PosUpdate()
    for i in range(len(PlanetVar)):
        PlanetVar[i].pos = vector(*main.PlanetPos[i]) #updates planet pos
    rate(60) #update frequency of the app itself


