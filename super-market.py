import customtkinter as ctk
from tkinter import messagebox


ctk.set_appearance_mode("system")
ctk.set_default_color_theme("green")

PRODUCTS_FILE = "products.txt"
ADMIN_PASSWORD = "1234"

class SupermarketApp(ctk.CTk):

    def __init__ (self):
        super().__init__()
        self.title("SuperMarket")
        self.geometry("700x600+550+150")
        self.resizable(False, False)
        self.products = self.load_products()
        self.cart = {}
        self.show_main_menu()

    def load_products(self):
        products = {}
        with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if "," in line:
                    name, price = line.strip().split(",")
                    products[name] = float(price)
        return products

    def save_products(self):
        with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
            for name, price in self.products.items():
                f.write(f"{name},{price}\n")

    def show_main_menu(self):
        self.clear_window()
        title = ctk.CTkLabel(self, text="Welcome to our Super Market", font=("Arial", 32, "bold" ))
        title.pack(pady=40)
        title = ctk.CTkLabel(self, text="Enjoy Shopping", font=("Arial", 28, "bold"))
        title.pack(pady=40)
        ctk.CTkButton(self, text="Customer Login", width=200, height=50, font=("Arial", 16, "bold") ,command=self.show_customer_page, fg_color="#3676A9").pack(pady=20)
        ctk.CTkButton(self,text="Admin Login", width=200, height=50 ,fg_color=("#156CB3"), command=self.admin_login).pack(pady=10)

    def show_customer_page(self):
        self.clear_window()
        title = ctk.CTkLabel(self, text="Products", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        frame = ctk.CTkScrollableFrame(self, width=450, height=350)
        frame.pack(pady=10)
        self.entries = {}
        for name, price in self.products.items():
            row = ctk.CTkFrame(frame)
            row.pack(fill="x", pady=5, padx=10)
            ctk.CTkLabel(row, text=f"{name} - {price}", font=("Arial", 16)).pack(side="left", padx=10)
            entry = ctk.CTkEntry(row, width=60, placeholder_text="0")
            entry.pack(side="right", padx=10)
            self.entries[name] = entry
        ctk.CTkButton(self, text="Invoice", fg_color=("#156CB3"), font=("Arial", 16), command=self.show_invoice_page).pack(pady=20)
        ctk.CTkButton(self, text="Back",fg_color=("#156CB3"), font=("Arial", 16), command=self.show_main_menu).pack()

    def admin_login (self):
        self.clear_window()
        title = ctk.CTkLabel(self, text="Admin Login", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        ctk.CTkLabel(self, text="Password", font=("Arial", 16)).pack(pady=10)
        password_entry = ctk.CTkEntry( self,show="*", width=180)
        password_entry.pack(pady=5)


        def check_password():
            if password_entry.get() == ADMIN_PASSWORD:
                
                self.show_admin_panel()
            else:
                messagebox.showerror("Access Denied", "Incorrect password!")
        ctk.CTkButton(self,  text="Enter",fg_color=("#156CB3"), font=("Arial", 16), command=check_password).pack(pady=15)
        ctk.CTkButton(self, text="Back",fg_color=("#156CB3"), font=("Arial", 16), command=self.show_main_menu).pack()


    def show_invoice_page(self):
        self.cart.clear()
        for name, entry in self.entries.items():
            try:
                qty = int(entry.get() or 0)
                if qty > 0:
                    self.cart[name] = (qty, self.products[name])
            except ValueError:
                messagebox.showerror("Error!!", f" the '{name}' quantity is invalid!")
                return
        if not self.cart:
            messagebox.showwarning("Error!!", "you have not selected any product.")
            return
        self.clear_window()
        title = ctk.CTkLabel(self, text=" Shopping Invoice", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        frame = ctk.CTkScrollableFrame(self, width=450, height=350)
        frame.pack(pady=10)
        total = 0
        for name, (qty, price) in self.cart.items():
            line = f"{name} × {qty} = {qty * price:.2f} $"
            ctk.CTkLabel(frame, text=line, font=("Arial", 16)).pack(anchor="w", pady=3)
            total += qty * price
        ctk.CTkLabel(frame, text=f"\n💰  Total: {total:.2f}", font=("Arial", 18, "bold")).pack(pady=10)
        ctk.CTkButton(self, text=" Go to Payment", fg_color="#3676A9", font=("Arial", 16), command=self.confirm_purchase).pack(pady=10)
        ctk.CTkButton(self, text="Back to shop", fg_color="green", font=("Arial", 16), command=self.show_customer_page).pack()

    def confirm_purchase(self):
        messagebox.showinfo("Purchase Completed", "Your purchase has been successfully recorded!")
        self.show_main_menu()

    def show_admin_panel(self):
        self.clear_window()
        title = ctk.CTkLabel(self, text="Admin Panel ", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        frame = ctk.CTkScrollableFrame(self, width=450, height=350)
        frame.pack(pady=10)
        self.entries_admin = {}
        for name, price in self.products.items():
            row = ctk.CTkFrame(frame)
            row.pack(fill="x", pady=5, padx=10)
            name_entry = ctk.CTkEntry(row, width=150)
            name_entry.insert(0, name)
            name_entry.pack(side="left", padx=5)
            price_entry = ctk.CTkEntry(row, width=80)
            price_entry.insert(0, str(price))
            price_entry.pack(side="left", padx=5)
            del_btn = ctk.CTkButton(row, text="Remove", width=50, fg_color="#3676A9",command=lambda n=name: self.delete_product(n))
            del_btn.pack(side="right", padx=5)
            self.entries_admin[name] = (name_entry, price_entry)
        ctk.CTkButton(self, text=" Add new product", font=("Arial", 16), command=self.add_product).pack(pady=10)
        ctk.CTkButton(self, text="Save ", font=("Arial", 16), command=self.save_admin_changes).pack(pady=5)
        ctk.CTkButton(self, text="Back", font=("Arial", 16), command=self.show_main_menu).pack(pady=10)

    def add_product(self):
        self.clear_window()
        title = ctk.CTkLabel(self, text="Admin Login", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        ctk.CTkLabel(self, text="product", font=("Arial", 14)).pack(pady=10)
        name_entry = ctk.CTkEntry(self, width=200)
        name_entry.pack()
        ctk.CTkLabel(self, text="price", font=("Arial", 14)).pack(pady=10)
        price_entry = ctk.CTkEntry(self, width=200)
        price_entry.pack()
        

        def save_new():
            try:
                name = name_entry.get().strip()
                price = float(price_entry.get())
                if name:
                    self.products[name] = price
                    self.save_products()
                    messagebox.showinfo("Success", f"Product '{name}'  added successfully!")
                    self.show_admin_panel()
            except ValueError:
                messagebox.showerror("Error", "price must be a valid number!")
        ctk.CTkButton(self, text="Add", font=("Arial", 16), fg_color="#3676A9", command=save_new ).pack(pady=20)
        ctk.CTkButton(self, text="Back",fg_color=("#156CB3"), font=("Arial", 16), command=self.show_main_menu).pack()

    def delete_product(self, name):
        if messagebox.askyesno("submit delete", f"do you want to remove '{name}' from products?"):
            self.products.pop(name, None)
            self.save_products()
            self.show_admin_panel()

    def save_admin_changes(self):
        new_products = {}
        for name, (n_entry, p_entry) in self.entries_admin.items():
            new_name = n_entry.get().strip()
            try:
                new_price = float(p_entry.get())
                if new_name:
                    new_products[new_name] = new_price
            except ValueError:
                messagebox.showerror("Error", f"price '{new_name}' is not valid !")
                return

        self.products = new_products
        self.save_products()
        messagebox.showinfo("save ", " Changes have been saved successfully!")

    def clear_window(self):
        for w in self.winfo_children():
            w.destroy()


app = SupermarketApp()
app.mainloop()