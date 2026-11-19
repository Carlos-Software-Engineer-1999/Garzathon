import os
import sys
import json
import time

# Ajuste de ruta para importaciones relativas al ejecutar main.py
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from modelos import Producto
from gestor import GestorInventario
from excepciones import (
    InventarioError, ProductoNoEncontradoError, 
    ProductoDuplicadoError, StockInsuficienteError
)
from persistencia import (
    cargar_productos_json, guardar_productos_json, 
    guardar_movimientos_json, exportar_productos_csv
)

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    input("\nPresione Enter para continuar...")

def ejecutar_benchmark():
    print("\n--- BENCHMARK COMPARATIVO ---")
    archivos = ["inventario_pequeno.json", "inventario_mediano.json", "inventario_grande.json"]
    base_dir = os.path.dirname(os.path.abspath(__file__))
    datos_dir = os.path.abspath(os.path.join(base_dir, "..", "..", "datos"))
    
    if not os.path.exists(datos_dir):
        print(f"Directorio de datos no encontrado en: {datos_dir}")
        return

    for archivo in archivos:
        filepath = os.path.join(datos_dir, archivo)
        if not os.path.exists(filepath):
            print(f"Archivo {archivo} no encontrado. Genérelo ejecutando datos/generar_datos.py.")
            continue
            
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        gestor = GestorInventario()
        for p_data in data["productos"]:
            try:
                gestor.registrar_producto(Producto.from_dict(p_data))
            except Exception:
                pass 
                
        inicio = time.perf_counter()
        resultados = gestor.procesar_lote_movimientos(data.get("movimientos_lote", []))
        fin = time.perf_counter()
        
        tiempo_ms = (fin - inicio) * 1000
        exitosos = sum(1 for r in resultados if r["status"] == "OK")
        fallidos = sum(1 for r in resultados if r["status"] == "ERROR")
        
        print(f"\n[+] Archivo: {archivo}")
        print(f"    - Productos en catálogo: {len(data['productos'])}")
        print(f"    - Movimientos procesados: {len(data.get('movimientos_lote', []))}")
        print(f"    - Tiempo total en Python: {tiempo_ms:.2f} ms")
        print(f"    - Éxitos: {exitosos} | Fallos: {fallidos}")

def menu_principal(gestor):
    while True:
        limpiar_pantalla()
        print("=" * 55)
        print("   SISTEMA POLÍGLOTA DE CONTROL DE INVENTARIOS (PYTHON)")
        print("=" * 55)
        print("1. Registrar nuevo producto")
        print("2. Modificar información de producto")
        print("3. Consultar producto por código")
        print("4. Buscar productos por nombre o categoría")
        print("5. Registrar ENTRADA de mercancía")
        print("6. Registrar SALIDA de mercancía")
        print("7. Generar alertas de bajo inventario")
        print("8. Consultar historial de movimientos")
        print("9. Calcular valor total del inventario")
        print("10. Ordenar productos")
        print("11. Generar reportes específicos")
        print("12. Procesar lote de movimientos (Simulacro JSON)")
        print("13. Exportar datos (JSON/CSV)")
        print("14. Ejecutar Benchmark comparativo (Tiempos)")
        print("15. Salir")
        print("=" * 55)
        
        opcion = input("Seleccione una opción: ")
        
        try:
            if opcion == "1":
                codigo = input("Código (ej. PROD-001): ")
                nombre = input("Nombre: ")
                categoria = input("Categoría (Electrónica, Oficina, etc.): ")
                precio_unitario = float(input("Precio unitario (> 0): "))
                existencia = int(input("Existencia inicial (>= 0): "))
                stock_minimo = int(input("Stock mínimo (>= 0): "))
                
                if precio_unitario <= 0 or existencia < 0 or stock_minimo < 0:
                    print("Error: Valores numéricos inválidos.")
                else:
                    prod = Producto(codigo, nombre, categoria, precio_unitario, existencia, stock_minimo)
                    gestor.registrar_producto(prod)
                    print("Producto registrado exitosamente.")
                    
            elif opcion == "2":
                codigo = input("Código del producto a modificar: ")
                prod = gestor.consultar_producto(codigo)
                print(f"Modificando: {prod.nombre} (Deje en blanco para conservar el valor actual)")
                
                nombre = input(f"Nuevo nombre [{prod.nombre}]: ")
                categoria = input(f"Nueva categoría [{prod.categoria}]: ")
                precio = input(f"Nuevo precio [{prod.precio_unitario}]: ")
                minimo = input(f"Nuevo stock mínimo [{prod.stock_minimo}]: ")
                
                gestor.modificar_producto(
                    codigo,
                    nombre if nombre else None,
                    categoria if categoria else None,
                    float(precio) if precio else None,
                    int(minimo) if minimo else None
                )
                print("Producto modificado correctamente.")
                
            elif opcion == "3":
                codigo = input("Código del producto: ")
                prod = gestor.consultar_producto(codigo)
                print(f"\n--- Detalle Producto ---")
                print(f"Código: {prod.codigo}")
                print(f"Nombre: {prod.nombre}")
                print(f"Categoría: {prod.categoria}")
                print(f"Precio: ${prod.precio_unitario:.2f}")
                print(f"Existencia actual: {prod.existencia}")
                print(f"Stock Mínimo: {prod.stock_minimo}")
                
            elif opcion == "4":
                termino = input("Ingrese nombre o categoría a buscar: ")
                resultados = gestor.buscar_productos(termino)
                if not resultados:
                    print("No se encontraron productos que coincidan.")
                else:
                    print(f"\n--- Resultados ({len(resultados)}) ---")
                    for p in resultados:
                        print(f"{p.codigo} | {p.nombre} | {p.categoria} | Exist: {p.existencia}")
                        
            elif opcion == "5":
                codigo = input("Código del producto: ")
                cantidad = int(input("Cantidad a ingresar: "))
                motivo = input("Motivo de entrada: ")
                mov = gestor.registrar_movimiento(codigo, "ENTRADA", cantidad, motivo)
                print(f"Entrada registrada. Nueva existencia: {mov.existencia_resultante}")
                
            elif opcion == "6":
                codigo = input("Código del producto: ")
                cantidad = int(input("Cantidad a retirar: "))
                motivo = input("Motivo de salida: ")
                mov = gestor.registrar_movimiento(codigo, "SALIDA", cantidad, motivo)
                print(f"Salida registrada. Nueva existencia: {mov.existencia_resultante}")
                
            elif opcion == "7":
                alertas = gestor.obtener_alertas_bajo_inventario()
                print("\n--- ALERTAS DE REABASTECIMIENTO ---")
                if not alertas:
                    print("Todo el inventario está por encima del stock mínimo.")
                else:
                    for p in alertas:
                        status = "AGOTADO" if p.existencia == 0 else "BAJO INVENTARIO"
                        print(f"[{status}] {p.codigo} - {p.nombre}: Existencia {p.existencia} (Mínimo: {p.stock_minimo})")
                        
            elif opcion == "8":
                codigo = input("Filtrar por código (Enter para todos): ")
                tipo = input("Filtrar por tipo ENTRADA/SALIDA (Enter para todos): ")
                movs = gestor.obtener_historial(codigo if codigo else None, tipo.upper() if tipo else None)
                
                print(f"\n--- Historial de Movimientos ({len(movs)}) ---")
                for m in movs:
                    print(f"{m.fecha_hora[:16]} | {m.tipo} | {m.codigo_producto} | Cant: {m.cantidad} | {m.motivo}")
                    
            elif opcion == "9":
                total, categorias = gestor.calcular_valor_inventario()
                print(f"\n--- Valorización del Inventario ---")
                print(f"Valor Total: ${total:.2f}")
                print("Desglose por categoría:")
                for cat, val in categorias.items():
                    print(f"  - {cat}: ${val:.2f}")
                    
            elif opcion == "10":
                criterio = input("Ordenar por (precio / existencia / categoria): ").lower()
                orden = input("¿Orden descendente? (S/N): ").upper() == 'S'
                productos = gestor.ordenar_productos(criterio, orden)
                
                print(f"\n--- Productos ordenados por {criterio} ---")
                for p in productos:
                    print(f"{p.codigo} | {p.nombre} | {p.categoria} | ${p.precio_unitario} | Exist: {p.existencia}")
                    
            elif opcion == "11":
                print("\n--- REPORTES ESPECÍFICOS ---")
                print("1. Productos Disponibles (existencia > 0)")
                print("2. Productos Agotados (existencia == 0)")
                print("3. Productos con Bajo Inventario")
                print("4. Productos de Mayor Valor (Top 5)")
                subop = input("Seleccione reporte: ")
                
                if subop == "1":
                    res = gestor.reporte_disponibles()
                    print(f"\n--- Disponibles ({len(res)}) ---")
                    for p in res: print(f"{p.codigo} | {p.nombre} | {p.existencia} unidades")
                elif subop == "2":
                    res = gestor.reporte_agotados()
                    print(f"\n--- Agotados ({len(res)}) ---")
                    for p in res: print(f"{p.codigo} | {p.nombre}")
                elif subop == "3":
                    res = gestor.reporte_bajo_inventario()
                    print(f"\n--- Bajo Inventario ({len(res)}) ---")
                    for p in res: print(f"{p.codigo} | {p.nombre} | Exist: {p.existencia} (Min: {p.stock_minimo})")
                elif subop == "4":
                    res = gestor.reporte_mayor_valor()
                    print("\n--- Mayor Valor en Inventario ---")
                    for p, val in res:
                        print(f"{p.codigo} | {p.nombre} | Valor: ${val:.2f}")
                else:
                    print("Opción inválida.")
                    
            elif opcion == "12":
                print("\n--- Procesamiento por Lotes Simulado ---")
                lote = [
                    {"codigo": "PROD-001", "tipo": "ENTRADA", "cantidad": 10, "motivo": "Lote entrada"},
                    {"codigo": "PROD-002", "tipo": "SALIDA", "cantidad": 5, "motivo": "Lote salida"},
                    {"codigo": "PROD-003", "tipo": "SALIDA", "cantidad": 999, "motivo": "Falla forzada (Stock)"},
                    {"codigo": "INVALIDO", "tipo": "ENTRADA", "cantidad": 5, "motivo": "Falla forzada (No existe)"}
                ]
                print("Procesando lote de prueba...")
                res = gestor.procesar_lote_movimientos(lote)
                for r in res:
                    if r["status"] == "OK":
                        print(f"[ÉXITO] {r['detalle']['tipo']} de {r['detalle']['cantidad']} en {r['detalle']['codigo_producto']}")
                    else:
                        print(f"[RECHAZADO] {r['movimiento']['codigo']}: {r['detalle']}")
                        
            elif opcion == "13":
                print("\n--- Exportación de Datos ---")
                print("1. Exportar productos a JSON")
                print("2. Exportar productos a CSV")
                print("3. Exportar historial de movimientos a JSON")
                subop = input("Seleccione opción: ")
                
                if subop == "1":
                    guardar_productos_json(gestor.productos.values(), "productos_export.json")
                    print("Exportado a productos_export.json")
                elif subop == "2":
                    exportar_productos_csv(gestor.productos.values(), "productos_export.csv")
                    print("Exportado a productos_export.csv")
                elif subop == "3":
                    guardar_movimientos_json(gestor.movimientos, "movimientos_export.json")
                    print("Exportado a movimientos_export.json")
                else:
                    print("Opción inválida.")
                    
            elif opcion == "14":
                ejecutar_benchmark()
                
            elif opcion == "15":
                print("Saliendo del sistema políglota...")
                break
            else:
                print("Opción inválida.")
                
        except ProductoNoEncontradoError as e:
            print(f"ERROR DE BÚSQUEDA: {e}")
        except ProductoDuplicadoError as e:
            print(f"ERROR DE REGISTRO: {e}")
        except StockInsuficienteError as e:
            print(f"ERROR DE STOCK: {e}")
        except InventarioError as e:
            print(f"ERROR DE SISTEMA: {e}")
        except ValueError:
            print("ERROR: Ingresó un tipo de dato incorrecto (ej. texto en vez de número).")
        except Exception as e:
            print(f"ERROR INESPERADO: {e}")
            
        pausar()

def cargar_datos_iniciales(gestor):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.abspath(os.path.join(base_dir, "..", "..", "datos", "inventario_pequeno.json"))
    
    if os.path.exists(filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for p_data in data.get("productos", []):
                gestor.registrar_producto(Producto.from_dict(p_data))
            print(f"Datos iniciales cargados ({len(gestor.productos)} productos).")
        except Exception as e:
            print(f"Error cargando datos iniciales: {e}")
    else:
        print("No se encontraron datos iniciales. El inventario está vacío.")

if __name__ == "__main__":
    gestor = GestorInventario()
    cargar_datos_iniciales(gestor)
    menu_principal(gestor)