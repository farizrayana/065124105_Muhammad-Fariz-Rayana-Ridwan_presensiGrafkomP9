from ursina import *

app = Ursina()

Sky()

Directionalight()

AmbientLight(  
    color = color.rgba(100, 100, 100, 0.5)
)

ground = Entity (
    model = 'plane',
    texture = 'white_cube',
    texture_scale = (30, 30),
    color = color.gray,
    collider = 'box'
)
player = Entity (
    model = 'sphere',
    color = color.red,
    scale = 2,
    position = (0, 1, 0),
    collider = 'sphere'
)

def update ():
    speed = 5 * time.dt
    if held_keys ['W']:
        player.z += speed

    if held_keys ['S']:
        player.z -= speed

    if held_keys ['A']:
        player.x -= speed

    if held_keys ['D']: 
        player.x += speed

    camera.position = player.position + Vec3(0, 5, -12)
    camera.look_at(player)

app.run()