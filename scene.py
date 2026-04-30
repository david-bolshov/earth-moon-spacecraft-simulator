from vpython import scene, vec, color
from config import SCENE_WIDTH, SCENE_HEIGHT, SCENE_RANGE


def setup_scene():
    scene.width = SCENE_WIDTH
    scene.height = SCENE_HEIGHT
    scene.background = color.black
    scene.forward = vec(-1, -0.3, -1)
    scene.up = vec(0, 1, 0)
    scene.range = SCENE_RANGE
