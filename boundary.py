from ursina import * 
from ursina import * 
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

ground = Entity(
    model = 'plane',
    collider = 'box',
    scale = 65,
    texture = 'grass',
    texture_scale = (4, 4)
)
wall_height = 5
wall_thickness = 1
ground_size = 65

Entity(
    model = 'cube',
    position = (0, wall_height/2, ground_size/2),
    scale = (ground_size, wall_height, wall_thickness),
    collider = 'box',
    visible = False
) 

Entity(
    model = 'cube',
    position = (0, wall_height/2, -ground_size/2),
    scale = (ground_size, wall_height, wall_thickness),
    collider = 'box',
    visible = False
) 

Entity(
    model = 'cube',
    position = (-ground_size/2, wall_height/2),
    scale = (wall_thickness, ground_size, wall_height),
    collider = 'box',
    visible = False
) 

Entity(
    model = 'cube',
    origin_y = -5,
    scale = 2,
    texture = 'brick',
    texture_scale = (1, 2),
    collider = 'box'
)

editor_camera = EditorCamera (
    enable = False,
    ignore_paused = True
)

player = FirstPersonController(
    model = 'cube',
    z = -10,
    color = color.red,
    originy = -5,
    speed = 8,
    collider = 'box'
)

player.collider = BoxCollider(
    player,
    Vec3 (e, 1, 0), 
    Vec3 (1, 2, 1),
)

sun = DirectionalLight()
sun. look_at(Vec3(1, -1, -1))

Sky ()

app.run ()
