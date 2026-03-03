import tkinter as tk
from tkinter import messagebox, ttk
from collections import deque


class Product:
    def __init__(self, package_id, name, category):
        self.id = package_id
        self.name = name
        self.category = category

    def __str__(self):
        return f"{self.category} - {self.name} (ID: {self.id})"


class WarehouseArray:
    def __init__(self):
        self.aisles = ["Electrónicos", "Hogar", "Libros", "Ropa", "Juguetes", "Deportes"]

    def get_aisles(self):
        return self.aisles


class LogisticsManager:
    def __init__(self):
        self.reception_queue = deque()
        self.truck_stack = []

    def enqueue_product(self, product):
        self.reception_queue.append(product)

    def move_to_truck(self):
        if self.reception_queue:
            product = self.reception_queue.popleft() 
            self.truck_stack.append(product) 
            return product
        return None

    def dispatch_from_truck(self):
        if self.truck_stack:
            return self.truck_stack.pop() 
        return None

    def reset_system(self):
        self.reception_queue.clear()
        self.truck_stack.clear()


class AmazonDashboard:
    def __init__(self, root):
        self.warehouse = WarehouseArray()
        self.logistics = LogisticsManager()
        
        self.root = root
        self.root.title("Centro Logistico - Amazon")
        self.root.geometry("1024x768")
        self.root.configure(bg="#f4f4f4")
        
        self.render_header()
        self.render_main_container()

    def render_header(self):
        header = tk.Frame(self.root, bg="#232f3e", height=60)
        header.pack(fill="x")
        tk.Label(header, text="CONTROL DE LOGÍSTICA AMAZON", bg="#232f3e", 
                 fg="white", font=("Segoe UI", 16, "bold")).pack(pady=15)

    def render_main_container(self):
        container = tk.Frame(self.root, bg="#f4f4f4")
        container.pack(fill="both", expand=True, padx=20, pady=20)

        # PASILLOS
        col1 = tk.LabelFrame(container, text=" REGISTRO  ", font=("Arial", 10, "bold"))
        col1.place(relx=0, rely=0, relwidth=0.3, relheight=1)

        for i, cat in enumerate(self.warehouse.get_aisles()):
            tk.Label(col1, text=f"Pasillo {i}: {cat}", anchor="w").pack(fill="x", padx=10, pady=2)

        self.ent_id = self.create_input(col1, "ID Paquete:")
        self.ent_name = self.create_input(col1, "Nombre del Producto:")
        
        tk.Label(col1, text="Categoría:").pack()
        self.cmb_cat = ttk.Combobox(col1, values=self.warehouse.get_aisles(), state="readonly")
        self.cmb_cat.pack(padx=10, pady=5)
        
        tk.Button(col1, text="REGISTRAR", bg="#ff9900", command=self.handle_registration).pack(pady=20, fill="x", padx=20)
        
        # Opción para Reiniciar
        tk.Button(col1, text="RESETEAR TODO", bg="#d9534f", fg="white", command=self.handle_reset).pack(pady=10, fill="x", padx=20)

        # COLA
        col2 = tk.LabelFrame(container, text="  COLA DE PROCESAMIENTO ", font=("Arial", 10, "bold"))
        col2.place(relx=0.32, rely=0, relwidth=0.35, relheight=1)
        self.list_q = tk.Listbox(col2, font=("Consolas", 10))
        self.list_q.pack(fill="both", expand=True, padx=10, pady=10)
        tk.Button(col2, text="CARGAR CAMIÓN ➡️", bg="#37475a", fg="white", command=self.handle_loading).pack(pady=15, fill="x", padx=20)

        # PILA
        col3 = tk.LabelFrame(container, text=" CAMIÓN ", font=("Arial", 10, "bold"), fg="#c45500")
        col3.place(relx=0.69, rely=0, relwidth=0.31, relheight=1)
        self.list_s = tk.Listbox(col3, font=("Consolas", 10), bg="#fffcf5")
        self.list_s.pack(fill="both", expand=True, padx=10, pady=10)
        tk.Button(col3, text="ENTREGAR PRODUCTO", bg="#111", fg="white", command=self.handle_dispatch).pack(pady=15, fill="x", padx=20)

    def create_input(self, parent, label_text):
        tk.Label(parent, text=label_text).pack()
        entry = tk.Entry(parent, font=("Arial", 11))
        entry.pack(padx=10, pady=5)
        return entry

    def handle_registration(self):
        p_id, p_name, p_cat = self.ent_id.get(), self.ent_name.get(), self.cmb_cat.get()
        if p_id and p_name and p_cat:
            new_prod = Product(p_id, p_name, p_cat)
            self.logistics.enqueue_product(new_prod)
            self.refresh_ui()
            self.ent_id.delete(0, tk.END); self.ent_name.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Debe llenar todos los campos :D")

    def handle_loading(self):
        if not self.logistics.move_to_truck():
            messagebox.showinfo("Info", "No hay paquetes en cola")
        self.refresh_ui()

    def handle_dispatch(self):
        delivered = self.logistics.dispatch_from_truck()
        if delivered:
            messagebox.showinfo("Entrega", f"Entregado: {delivered}\n")
            self.refresh_ui()
        else:
            messagebox.showwarning("Error", "Camión vacío")

    def handle_reset(self):
        
        confirm = messagebox.askyesno("Confirmar", "¿Está seguro de que desea limpiar todos los datos?")
        if confirm:
            self.logistics.reset_system()
            self.refresh_ui()
            messagebox.showinfo("Reset", "El sistema ha sido reiniciado.")

    def refresh_ui(self):
        self.list_q.delete(0, tk.END)
        for p in self.logistics.reception_queue:
            self.list_q.insert(tk.END, f"  {p}")
        
        self.list_s.delete(0, tk.END)
        for p in reversed(self.logistics.truck_stack):
            self.list_s.insert(tk.END, f"  {p}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AmazonDashboard(root)
    root.mainloop()