world = [[], []]

def add_object(o, depeh = 0):
    world[depeh].append(o)

def update():
    for layer in world:
        for o in layer:
            o.update()

def render():
    for layer in world:
        for o in layer:
            o.draw()

def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

    print('월드에 존재하지 않은 객체를 삭제하려고 합니다.')