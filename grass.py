from pico2d import load_image


class Grass:
    def __init__(self, layer = 0):
        self.image = load_image('grass.png')
        self.layer = layer

    def draw(self):
        self.image.draw(400, 30)

    def update(self):
        pass
