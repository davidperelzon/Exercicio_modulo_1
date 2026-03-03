class Celular:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.bateria = 100

    def usar(self):
        print('Usando o celular...')
        self.bateria -= 10