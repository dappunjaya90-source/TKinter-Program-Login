import tkinter as tk
from tkinter import messagebox

def proses_login():
    username = entry_user.get()
    password = entry_pass.get()

    try:
        # 1a. Validasi Username: Harus berupa teks 
        if username.isdigit():
            messagebox.showwarning("Peringatan", "Username harus berupa teks, tidak boleh hanya angka!")
        # Cek apakah data kosong
        if not username or not password:
            messagebox.showwarning("Peringatan", "Username dan Password tidak boleh kosong!")
            return
        # 1b. Validasi Password: Harus berupa angka
        int(password)

        # 2. Pengecekan Username dan Password
        if username == "Ayu" and password == "2121":
            messagebox.showinfo("Login Berhasil", f"Selamat Datang DjoeGram, {username}!")
        else:
            messagebox.showerror("Login Gagal", "Username atau Password salah!")

    except ValueError as e:
        if "invalid literal for int()" in str(e):
            messagebox.showwarning("Peringatan Input", "Password harus berupa angka!")
        else:
            messagebox.showwarning("Peringatan Input", str(e))

# Jendela Utama
root = tk.Tk()
root.title("DjoeGram - Login")
root.geometry("350x450")

# Bagian Judul DjoeGram 
label_judul = tk.Label(
    root, 
    text="DjoeGram", 
    font=("Times New Roman", 32, "bold")
)
label_judul.pack(pady=40, padx=20)

# Input Username
tk.Label(root, text="Username (Teks):").pack()
entry_user = tk.Entry(root)
entry_user.pack(pady=5, ipady=5, ipadx=10)

# Input Password
tk.Label(root, text="Password (Angka):").pack()
entry_pass = tk.Entry(root, show="")
entry_pass.pack(pady=5, ipady=5, ipadx=10)

# Tombol Login 
btn_login = tk.Button(root, text="Login", command=proses_login)
btn_login.pack(pady=20)

root.mainloop()