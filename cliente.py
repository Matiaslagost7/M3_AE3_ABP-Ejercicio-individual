class Cliente:

    def __init__(self, id, nombre, cantidad_productos, cantidad_compras_frecuentes, monto_compras, promocion=False):
        self.id = id
        self.nombre = nombre
        self.cantidad_productos = cantidad_productos
        self.cantidad_compras_frecuentes = cantidad_compras_frecuentes
        self.monto_compras = monto_compras
        self.promocion = promocion

    def calcular_descuento(self):
        descuento = 0

        # Descuento por cantidad de productos (>= 10)
        if self.cantidad_productos > 10:
            descuento += 0.10
        elif self.cantidad_productos == 10:
            descuento += 0.10  # condición de borde

        # Descuento por compras frecuentes (>= 5)
        if self.cantidad_compras_frecuentes > 5:
            descuento += 0.05
        elif self.cantidad_compras_frecuentes == 5:
            descuento += 0.05  # condición de borde

        # Descuento por monto de compra (>= 500)
        if self.monto_compras > 500:
            descuento += 0.07
        elif self.monto_compras == 500:
            descuento += 0.07  # condición de borde

        # Descuento por promoción especial
        if self.promocion:
            descuento += 0.15

        # Limitar descuento máximo al 30%
        if descuento > 0.30:
            descuento = 0.30

        # Salida controlada: si no se cumple ninguna condición, descuento = 0
        if descuento == 0:
            descuento = 0

        return descuento

    def calcular_precio_final(self):
        descuento = self.calcular_descuento()
        precio_final = self.monto_compras * (1 - descuento)
        return precio_final

    def imprimir_factura(self):
        descuento = self.calcular_descuento()
        precio_final = self.calcular_precio_final()
        print(f"Factura para el cliente {self.nombre}")
        print(f"ID: {self.id}")
        print(f"Descuento: {descuento*100:.0f}%")
        print(f"Precio final: ${precio_final:.2f}")


# Pruebas con condiciones de borde y combinadas
cliente_1 = Cliente(1, "Jorge", 10, 5, 500, True)
cliente_1.imprimir_factura()

cliente_2 = Cliente(2, "Ana", 20, 10, 600, True)
cliente_2.imprimir_factura()

cliente_3 = Cliente(3, "Luis", 9, 4, 499, False)
cliente_3.imprimir_factura()