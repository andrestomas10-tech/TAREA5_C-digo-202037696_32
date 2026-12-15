
# FASE III: Consultas dinámicas controladas
# Escenario 2: MPU6050

registro_mpu = {
    "0x3b": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3d": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x6b": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

limite_consultas = 3

for intento in range(limite_consultas):
    direccion = input(
        "Ingrese una dirección (0x3b, 0x3d o 0x6b) "
        "o escriba 'salir': "
    ).strip().lower()

    if direccion == "salir":
        print("\nConsulta finalizada por el usuario.")
        break

    registro = registro_mpu.get(direccion)

    if registro is not None:
        print("\nRegistro encontrado")
        print("Dirección:", direccion)
        print("Nombre:", registro["register_name"])
        print("Máscara:", hex(registro["bit_mask"]))
        print("Frecuencia:", registro["sampling_rate"])
    else:
        print("\nRegistro no encontrado.")

print("\nFin de las consultas.")
