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
        self.aisles = ["Electrodomesticos", "Cinema", "Relojes", "Ropa", "Juguetes", "Deportes"]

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
    
    def reset_data(self):
        self.reception_queue.clear()
        self.truck_stack.clear()

class AmazonDashboard:
    def __init__(self, root):
        self.warehouse = WarehouseArray()
        self.logistics = LogisticsManager()
        
        self.root = root
        self.root.title("Centro Logístico - Amazon")
        self.root.geometry("1024x768")
        self.root.configure(bg="#ececec") 
        
        self.render_header()
        self.render_main_container()

    def render_header(self):
        header = tk.Frame(self.root, bg="#333333", height=70)
        header.pack(fill="x")
        # Se cambió "light" por "normal" para evitar el TclError
        tk.Label(header, text="CONTROL DE LOGÍSTICA AMAZON", bg="#333333", 
                 fg="#ffffff", font=("Helvetica", 18, "normal")).pack(pady=20)

    def render_main_container(self):
        container = tk.Frame(self.root, bg="#ececec")
        container.pack(fill="both", expand=True, padx=30, pady=20)

        style_frame = {"bg": "#ffffff", "highlightthickness": 1, "highlightbackground": "#cccccc", "padx": 15, "pady": 15}

        # REGISTRO
        col1 = tk.Frame(container, **style_frame)
        col1.place(relx=0, rely=0, relwidth=0.3, relheight=0.95)
        tk.Label(col1, text="PASILLOS / REGISTRO", bg="#ffffff", font=("Helvetica", 11, "bold"), fg="#555555").pack(pady=(0,10))

        for cat in self.warehouse.get_aisles():
            tk.Label(col1, text=f"• {cat}", bg="#ffffff", anchor="w", fg="#777777").pack(fill="x", padx=5)

        tk.Frame(col1, height=1, bg="#eeeeee").pack(fill="x", pady=15)

        self.ent_id = self.create_input(col1, "ID Paquete:")
        self.ent_name = self.create_input(col1, "Nombre del Producto:")
        
        tk.Label(col1, text="Categoría:", bg="#ffffff", fg="#555555").pack(pady=(5,0))
        self.cmb_cat = ttk.Combobox(col1, values=self.warehouse.get_aisles(), state="readonly")
        self.cmb_cat.pack(padx=10, pady=5, fill="x")
        
        tk.Button(col1, text="REGISTRAR", bg="#555555", fg="white", relief="flat", command=self.handle_registration).pack(pady=20, fill="x")
        tk.Button(col1, text="LIMPIAR TODO", bg="#eeeeee", fg="#aa3333", relief="flat", command=self.handle_reset).pack(pady=0, fill="x")

        # COLA
        col2 = tk.Frame(container, **style_frame)
        col2.place(relx=0.32, rely=0, relwidth=0.35, relheight=0.95)
        tk.Label(col2, text="COLA DE PROCESAMIENTO", bg="#ffffff", font=("Helvetica", 11, "bold"), fg="#555555").pack(pady=(0,10))
        
        self.list_q = tk.Listbox(col2, font=("Helvetica", 10), bg="#fafafa", bd=0, highlightthickness=1, highlightbackground="#eeeeee")
        self.list_q.pack(fill="both", expand=True, padx=5, pady=5)
        
        tk.Button(col2, text="CARGAR CAMIÓN ➡️", bg="#333333", fg="white", relief="flat", command=self.handle_loading).pack(pady=10, fill="x")

        # PILA
        col3 = tk.Frame(container, **style_frame)
        col3.place(relx=0.69, rely=0, relwidth=0.31, relheight=0.95)
        tk.Label(col3, text="CAMIÓN (LIFO)", bg="#ffffff", font=("Helvetica", 11, "bold"), fg="#555555").pack(pady=(0,10))
        
        self.list_s = tk.Listbox(col3, font=("Helvetica", 10), bg="#fafafa", bd=0, highlightthickness=1, highlightbackground="#eeeeee")
        self.list_s.pack(fill="both", expand=True, padx=5, pady=5)
        
        tk.Button(col3, text="ENTREGAR PRODUCTO", bg="#333333", fg="white", relief="flat", command=self.handle_dispatch).pack(pady=10, fill="x")

    def create_input(self, parent, label_text):
        tk.Label(parent, text=label_text, bg="#ffffff", fg="#555555").pack(pady=(5,0))
        entry = tk.Entry(parent, font=("Helvetica", 11), bg="#f9f9f9", relief="flat", highlightthickness=1, highlightbackground="#dddddd")
        entry.pack(padx=10, pady=5, fill="x")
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
        if messagebox.askyesno("Confirmar", "¿Desea limpiar los datos y empezar de cero?"):
            self.logistics.reset_data()
            self.refresh_ui()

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