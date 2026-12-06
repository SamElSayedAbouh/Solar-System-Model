import main; import ui; import settings; from vpython import *


update = False
def update(evt):
    global update
    if evt.checked:
        update = True
    else:
        update = False
checkbox(bind=update, text="update", update=True)


