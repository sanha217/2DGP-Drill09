# 레이어를 3단계로 분리 0: 잔디밭(소년 뒤) 1: 캐릭터 + 공 2: 잔디밭(소년 앞)
world = [[], [], []]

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