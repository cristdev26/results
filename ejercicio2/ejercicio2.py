"""
Actividad: Fase 5 - Evaluación Final POA
Estudiante: Cristian Salamanca
Curso: Fundamentos de Programación
Código Curso: 213022

Objetivo: Diseñar soluciones básicas de programación aplicando estructuras de control,
repetición, funciones y procedimientos bajo el paradigma estructurado.

Descripción: Programa que permite ingresar productos, asignarles categorías,
definir una promoción específica (categoría objetivo y umbral de precio) y mostrar qué 
productos reciben un descuento del 15%.
"""
import os
import platform

# Se listan categorías disponibles para los productos
CATEGORIAS = ["Entrada", "Plato Fuerte", "Postre", "Bebida", "Acompañamiento", "Sopa"]

def limpiar_pantalla():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def encabezado_principal():
    """
    Define el encabezado principal del programa.
    """
    print("=" * 70)
    print("   SISTEMA DE GESTIÓN DE PRECIOS - RESTAURANTE")
    print("   Aplicación de Promociones por Categoría")
    print("=" * 70)
    print()

def mostrar_categorias():
    """
    Aquí se listan las categorías disponibles numeradas.
    """
    print("\n--- CATEGORÍAS DISPONIBLES ---")
    for i, categoria in enumerate(CATEGORIAS, 1):
        print(f"{i}. {categoria}")
    print("-------------------------------")

def seleccionar_categoria():
    """
    Se define la selección de una categoría de la lista.    
    """
    while True:
        try:
            mostrar_categorias()
            opcion = int(input("Seleccione el número de la categoría del producto: "))
            if 1 <= opcion <= len(CATEGORIAS):
                return CATEGORIAS[opcion - 1]
            else:
                print(f"Opción inválida. Elija un número entre 1 y {len(CATEGORIAS)}")
        except ValueError:
            print("Error: Debe ingresar un número válido.")

def ingresar_productos():
    """
    Se solicita el ingreso de productos.
    Primero pide la cantidad (mínimo 6) y luego los datos de cada producto.
    Limpia la pantalla con cada ingreso para mantener solo los encabezados.
    Retorna un list con Matriz de productos ingresados [nombre, categoria, precio_base]
    """
    # Solicitar cantidad de productos (mínimo 6)
    while True:
        try:
            limpiar_pantalla()
            encabezado_principal()
            print("--- CONFIGURACIÓN INICIAL ---")
            cantidad = int(input("¿Cuántos productos desea ingresar? (mínimo 6): "))
            if cantidad >= 6:
                break
            else:
                print("Error: Ingrese al menos 6 productos. Presione Enter para continuar...")
                input()
        except ValueError:
            print("Error: Debe ingresar número entero válido. Presione Enter para continuar...")
            input()
    
    productos = []
    
    # Muestra estructura de tabla a llenar
    limpiar_pantalla()
    encabezado_principal()
    print("--- INGRESO DE PRODUCTOS ---")
    print()
    print("+" + "-" * 68 + "+")
    print(f"| {'N°':<4} | {'Producto':<25} | {'Categoría':<18} | {'Precio Base':<10} |")
    print("+" + "-" * 68 + "+")
    
    for i in range(cantidad):
        print(f"| {i+1:<4} | {' ':<25} | {' ':<18} | {' ':<10} |")
        print("+" + "-" * 68 + "+")
        
        # Solicitar datos del producto
        print(f"\n--- INGRESANDO PRODUCTO {i+1} de {cantidad} ---")
        
        # Solicitar nombre
        nombre = input("  Nombre del producto: ").strip()
        while not nombre:
            nombre = input("  Nombre no puede estar vacío. Ingrese nuevamente: ").strip()
        
        # Solicitar precio base
        while True:
            try:
                precio = float(input("  Precio base del producto: $"))
                if precio > 0:
                    break
                else:
                    print("  El precio debe ser mayor a 0.")
            except ValueError:
                print("  Error: Debe ingresar un número válido.")
        
        # Seleccionar categoría
        print("  Seleccione categoría:")
        categoria = seleccionar_categoria()
        
        # Agregar producto a la lista
        productos.append([nombre, categoria, precio])
        
        # Limpiar pantalla y mostrar el progreso actualizado
        if i < cantidad - 1:  # No limpiar después del último producto
            limpiar_pantalla()
            encabezado_principal()
            print("--- INGRESO DE PRODUCTOS ---")
            print()
            print("+" + "-" * 68 + "+")
            print(f"| {'N°':<4} | {'Producto':<25} | {'Categoría':<18} | {'Precio Base':<10} |")
            print("+" + "-" * 68 + "+")
            
            # Mostrar productos ya ingresados
            for j, prod in enumerate(productos):
                print(f"| {j+1:<4} | {prod[0]:<25} | {prod[1]:<18} | ${prod[2]:<9.2f} |")
                print("+" + "-" * 68 + "+")
            
            # Mostrar espacio para el siguiente producto
            for k in range(i + 1, cantidad):
                print(f"| {k+1:<4} | {' ':<25} | {' ':<18} | {' ':<10} |")
                print("+" + "-" * 68 + "+")
    
    # Mostrar tabla completa después de ingresar todos
    limpiar_pantalla()
    encabezado_principal()
    print("--- PRODUCTOS INGRESADOS EXITOSAMENTE ---")
    print()
    print("+" + "-" * 68 + "+")
    print(f"| {'N°':<4} | {'Producto':<25} | {'Categoría':<18} | {'Precio Base':<10} |")
    print("+" + "-" * 68 + "+")
    
    for j, prod in enumerate(productos):
        print(f"| {j+1:<4} | {prod[0]:<25} | {prod[1]:<18} | ${prod[2]:<9.2f} |")
        print("+" + "-" * 68 + "+")
    
    print("\n✓ Productos registrados correctamente.")
    input("\nPresione Enter para continuar configurando la promoción...")
    
    return productos

def definir_promocion():
    """
    Se solicita definir la promoción:
    - Categoría objetivo (categoría a aplicar el descuento)
    - Umbral de precio (precio mínimo a aplicar descuento)
    Retorna:
    tuple: (categoria_objetivo, umbral)
    """
    limpiar_pantalla()
    encabezado_principal()
    print("--- CONFIGURACIÓN DE PROMOCIÓN ---")
    print()
    print("Defina la categoría para aplicar el 15% de descuento:")
    categoria_objetivo = seleccionar_categoria()
    
    # Solicitar umbral de precio
    while True:
        try:
            print()
            umbral = float(input(f"Defina umbral de precio (mínimo para aplicar descuento a '{categoria_objetivo}'): $"))
            if umbral > 0:
                break
            else:
                print("El umbral debe ser mayor a 0.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")
    
    print(f"\n✓ Promoción configurada: {categoria_objetivo} con descuento del 15% para precios > ${umbral:.2f}")
    input("\nPresione Enter para ver los resultados...")
    
    return categoria_objetivo, umbral


def calcular_precio_final(producto, categoria_objetivo, umbral):
    """
    Se calcula el precio final aplicando promoción si cumple condiciones.
    Parámetros:
    producto: lista con [nombre, categoria, precio_base]
    categoria_objetivo: str, categoría que recibe promoción
    umbral: float, precio mínimo para aplicar descuento
    Retorna:
    float: precio final después de aplicar promoción (o precio base si no aplica)
    """
    categoria = producto[1]
    precio_base = producto[2]
    
    # Verifica que la condición esta correcta para aplicar descuento del 15%
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
        return precio_final
    else:
        return precio_base


def mostrar_resultados_finales(productos, categoria_objetivo, umbral):
    """
    Se muestra la tabla final con precios base y finales,
    indicando con (*) productos que recibieron descuento.
    Parámetros:
    productos: list, matriz con [nombre, categoria, precio_base]
    categoria_objetivo: str, categoría que recibe promoción
    umbral: float, precio mínimo para aplicar descuento
    """
    limpiar_pantalla()
    encabezado_principal()
    print("--- RESULTADOS: LA APLICACIÓN DE PROMOCIÓN ---")
    print()
    
    # Mostrar configuración de la promoción
    print("CONFIGURACIÓN DE PROMOCIÓN A PRODUCTOS:")
    print(f"  • Categoría objetivo: {categoria_objetivo}")
    print(f"  • Umbral de precio: > ${umbral:.2f}")
    print(f"  • Descuento aplicado: 15%")
    print()
    
    # Mostrar tabla de resultados
    print("+" + "-" * 90 + "+")
    print(f"| {'N°':<4} | {'Producto':<25} | {'Categoría':<18} | {'Precio Base':<12} | {'Precio Final':<12} |")
    print("+" + "-" * 90 + "+")
    
    productos_con_descuento = 0
    
    for i, producto in enumerate(productos, 1):
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)
        
        # Verificar si se aplicó descuento y se muestra signo asterisco
        if categoria == categoria_objetivo and precio_base > umbral:
            print(f"| {i:<4} | {nombre:<25} | {categoria:<18} | ${precio_base:<11.2f} | ${precio_final:<11.2f} | *")
            productos_con_descuento += 1
        else:
            print(f"| {i:<4} | {nombre:<25} | {categoria:<18} | ${precio_base:<11.2f} | ${precio_final:<11.2f} |")
    
    print("+" + "-" * 90 + "+")
    
    # Leyenda
    if productos_con_descuento > 0:
        print("\n* Producto(s) con descuento del 15% aplicado")
    else:
        print("\nNOTA: Ningún producto cumplió las condiciones para recibir descuento.")
    
    # Estadísticas
    print("\n--- ESTADÍSTICAS DE LA PROMOCIÓN ---")
    print(f"  • Total de productos ingresados: {len(productos)}")
    print(f"  • Productos que recibieron descuento: {productos_con_descuento}")
    print(f"  • Productos sin descuento: {len(productos) - productos_con_descuento}")
    
    if productos_con_descuento > 0:
        # Calcula el costo de ahorro total
        ahorro_total = 0
        for producto in productos:
            if producto[1] == categoria_objetivo and producto[2] > umbral:
                ahorro_total += producto[2] * 0.15
        print(f"  • Ahorro total para el cliente: ${ahorro_total:.2f}")
    
    print()


def main():
    """
    Función principal que organiza la ejecución completa del programa.
    """
    # Paso 1: Solicita el ingreso de productos (mínimo 6) con limpieza de pantalla
    productos = ingresar_productos()
    
    # Paso 2: Define la promoción (categoría objetivo y umbral)
    categoria_objetivo, umbral = definir_promocion()
    
    # Paso 3: Mostrar resultados finales con la promoción aplicada
    mostrar_resultados_finales(productos, categoria_objetivo, umbral)
    
    print("*** PROGRAMA FINALIZADO ***")
    print()
    
# Ejecuta el llamado a todo el programa
if __name__ == "__main__":
    main()