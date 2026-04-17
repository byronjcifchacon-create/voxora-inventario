import requests

productos = {
    "1": {"nombre": "Dragon STL", "precio_usd": 12.50},
    "2": {"nombre": "Maceta Geométrica STL", "precio_usd": 8.00},
    "3": {"nombre": "Soporte Celular STL", "precio_usd": 5.75},
    "4": {"nombre": "Figura Coleccionable STL", "precio_usd": 15.00}
}

print("=== CATÁLOGO VOXORA ===")
for numero, producto in productos.items():
    print(f"{numero}. {producto['nombre']} - ${producto['precio_usd']} USD")

opcion = input("\nEscogé un producto (1-4): ")

if opcion in productos:
    producto = productos[opcion]
    print(f"\nSeleccionaste: {producto['nombre']}")

    moneda = input("¿Querés ver el precio en (Q)uetzales o (D)ólares? ")

    if moneda.upper() == "Q":
        respuesta = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
        datos = respuesta.json()
        tipo_cambio = datos["rates"]["GTQ"]
        precio_gtq = producto["precio_usd"] * tipo_cambio
        print(f"Precio: Q{precio_gtq:.2f} (tipo de cambio: {tipo_cambio})")
    elif moneda.upper() == "D":
        print(f"Precio: ${producto['precio_usd']:.2f} USD")
    else:
        print("Opción no válida. Escribí Q o D.")
else:
    print("Producto no encontrado.")