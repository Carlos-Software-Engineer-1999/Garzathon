import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

# --- DATOS EN MEMORIA (Sin base de datos) ---
usuarios = {"admin": "1234"}
productos = {
    "001": {"nombre": "Zapatos Neo", "precio": 500.0, "stock": 15},
    "002": {"nombre": "Tenis Converse", "precio": 800.0, "stock": 20},
    "003": {"nombre": "Mocasines", "precio": 650.0, "stock": 10},
}
carrito = []

# --- FUNCIONES DEL SISTEMA ---
def login():
    usr = entry_usuario.get()
    pwd = entry_contrasena.get()
    if usuarios.get(usr) == pwd:
        ventana_login.destroy()
        abrir_menu_principal()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")

def abrir_menu_principal():
    global ventana_principal
    ventana_principal = tk.Tk()
    ventana_principal.title("Sistema Punto de Venta - Tienda")
    ventana_principal.geometry("600x400")

    tk.Label(ventana_principal, text="Menú Principal", font=("Arial", 16)).pack(pady=20)
    tk.Button(ventana_principal, text="Nueva Venta", command=abrir_ventana_venta, width=20).pack(pady=10)
    tk.Button(ventana_principal, text="Inventario", command=abrir_ventana_inventario, width=20).pack(pady=10)
    tk.Button(ventana_principal, text="Salir", command=ventana_principal.quit, width=20).pack(pady=10)

def abrir_ventana_inventario():
    ventana_inv = tk.Toplevel(ventana_principal)
    ventana_inv.title("Inventario")
    ventana_inv.geometry("500x300")

    tree = ttk.Treeview(ventana_inv, columns=("ID", "Nombre", "Precio", "Stock"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Precio", text="Precio")
    tree.heading("Stock", text="Stock")
    
    for cod, prod in productos.items():
        tree.insert("", tk.END, values=(cod, prod["nombre"], prod["precio"], prod["stock"]))
    tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

def abrir_ventana_venta():
    ventana_venta = tk.Toplevel(ventana_principal)
    ventana_venta.title("Punto de Venta")
    ventana_venta.geometry("600x500")

    tk.Label(ventana_venta, text="Código del Producto:").grid(row=0, column=0, padx=5, pady=5)
    entry_codigo = tk.Entry(ventana_venta)
    entry_codigo.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(ventana_venta, text="Cantidad:").grid(row=0, column=2, padx=5, pady=5)
    entry_cantidad = tk.Entry(ventana_venta)
    entry_cantidad.grid(row=0, column=3, padx=5, pady=5)

    lista_carrito = tk.Listbox(ventana_venta, width=70, height=15)
    lista_carrito.grid(row=2, column=0, columnspan=4, padx=10, pady=10)

    def agregar_carrito():
        cod = entry_codigo.get()
        try:
            cant = int(entry_cantidad.get())
        except ValueError:
            messagebox.showwarning("Error", "Cantidad inválida")
            return

        if cod in productos and productos[cod]["stock"] >= cant:
            precio = productos[cod]["precio"]
            importe = precio * cant
            carrito.append({"cod": cod, "nombre": productos[cod]["nombre"], "cant": cant, "precio": precio, "importe": importe})
            productos[cod]["stock"] -= cant # Descuenta del stock en memoria
            actualizar_lista()
            entry_codigo.delete(0, tk.END)
            entry_cantidad.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Producto no encontrado o stock insuficiente")

    def actualizar_lista():
        lista_carrito.delete(0, tk.END)
        for item in carrito:
            lista_carrito.insert(tk.END, f"{item['cant']} x {item['nombre']} - ${item['precio']} (Importe: ${item['importe']})")

    def generar_ticket():
        if not carrito:
            messagebox.showwarning("Error", "El carrito está vacío")
            return
            
        subtotal = sum(item["importe"] for item in carrito)
        iva = subtotal * 0.16
        total = subtotal + iva

        ticket_texto = "--- TICKET DE VENTA ---\n"
        ticket_texto += f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        ticket_texto += "-----------------------\n"
        for item in carrito:
            ticket_texto += f"{item['nombre']}\n  {item['cant']} x ${item['precio']} = ${item['importe']}\n"
        ticket_texto += "-----------------------\n"
        ticket_texto += f"Subtotal: ${subtotal:.2f}\n"
        ticket_texto += f"IVA (16%): ${iva:.2f}\n"
        ticket_texto += f"TOTAL: ${total:.2f}\n"
        ticket_texto += "--- GRACIAS POR SU COMPRA ---"

        messagebox.showinfo("Ticket Generado", ticket_texto)
        carrito.clear()
        actualizar_lista()

    tk.Button(ventana_venta, text="Agregar", command=agregar_carrito).grid(row=1, column=1, pady=5)
    tk.Button(ventana_venta, text="Generar Ticket", command=generar_ticket).grid(row=3, column=1, columnspan=2, pady=10)

# --- INTERFAZ LOGIN ---
ventana_login = tk.Tk()
ventana_login.title("Iniciar Sesión Zapt V1.0")
ventana_login.geometry("300x200")

tk.Label(ventana_login, text="Usuario:").pack(pady=5)
entry_usuario = tk.Entry(ventana_login)
entry_usuario.pack(pady=5)

tk.Label(ventana_login, text="Contraseña:").pack(pady=5)
entry_contrasena = tk.Entry(ventana_login, show="*")
entry_contrasena.pack(pady=5)

tk.Button(ventana_login, text="Iniciar sesión", command=login).pack(pady=15)

ventana_login.mainloop()