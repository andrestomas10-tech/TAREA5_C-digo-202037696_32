# ESCENARIO 5: Código corregido según el datasheet del INA219

chequeo_baterias = True
voltios = 25.0

while chequeo_baterias:

    if voltios > 26:
        print("¡PELIGRO: Sobretensión. Fusible abierto")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Desconexión de carga por baja tensión")
        voltios += 1.0

    elif voltios >= 21 and voltios <= 26:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2
