import customtkinter as ctk
import requests

API = "http://127.0.0.1:8000"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Modern App")
        self.geometry("300x260")

        self.username = ctk.CTkEntry(self, placeholder_text="Username")
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(self, placeholder_text="Password", show="*")
        self.password.pack(pady=10)

        ctk.CTkButton(self, text="Register", command=self.register).pack(pady=5)
        ctk.CTkButton(self, text="Login", command=self.login).pack(pady=5)

        self.label = ctk.CTkLabel(self, text="")
        self.label.pack(pady=10)

    def register(self):
        u = self.username.get()
        p = self.password.get()
        r = requests.post(f"{API}/register", params={"username": u, "password": p}).json()
        self.label.configure(text=r)

    def login(self):
        u = self.username.get()
        p = self.password.get()
        r = requests.post(f"{API}/login", params={"username": u, "password": p}).json()
        self.label.configure(text=r)

if __name__ == "__main__":
    App().mainloop()
