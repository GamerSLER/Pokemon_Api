class Pokemon:
    def __init__(self, nombre, descripcion, movimientos, tipos, stats):
        self.nombre = nombre
        self.descripcion = descripcion
        self.movimientos = movimientos
        self.tipos = tipos
        self.stats = stats

    def __str__(self):
        return f"{self.name} | Tipo(s): {self.tipos}"
