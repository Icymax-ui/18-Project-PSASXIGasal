import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Pembelian Ticket Bus")
window.geometry("500x450")



style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="#5dc0df")
style.configure("TLabel", background="#5dc0df", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=5)
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#5dc0df", foreground="white")
style.configure("Treeview", background="#fafafa", fieldbackground="#fafafa", foreground="black")


hal1 = ttk.Frame(window)
hal2 = ttk.Frame(window)
hal3 = ttk.Frame(window)
hal4 = ttk.Frame(window)
hal5 = ttk.Frame(window)

for f in (hal1, hal2, hal3, hal4, hal5):
    f.place(relx=0, rely=0, relwidth=1, relheight=1)

def page1():
    hal1.tkraise()
def page2(): 
    hal2.tkraise()
def page3(): 
    hal3.tkraise()
def page4(): 
    hal4.tkraise()
def page5(): 
    hal5.tkraise()


data_list = []

def login():
    user = entry_user.get()
    pw = entry_pw.get()
    if user == "max" and pw == "max1234":
        error_lbl.config(text="")
        entry_user.delete(0, tk.END)
        entry_pw.delete(0, tk.END)
        page2()
    else:
        error_lbl.config(text="Login gagal", foreground="red")


ttk.Label(hal1, text="LOGIN", font=("", 22)).pack(pady=15)

ttk.Label(hal1, text="Username").pack()
entry_user = ttk.Entry(hal1)
entry_user.pack(pady=5)

ttk.Label(hal1, text="Password").pack()
entry_pw = ttk.Entry(hal1, show="*")
entry_pw.pack(pady=5)

error_lbl = ttk.Label(hal1, text="", font=("", 10))
error_lbl.pack(pady=5)

ttk.Button(hal1, text="Login", command=login).pack(pady=10)

ttk.Label(hal2, text="INPUT DATA", font=("", 20)).pack(pady=10)


ttk.Label(hal2, text="Nama:").pack()
name_entry = ttk.Entry(hal2)
name_entry.pack()


ttk.Label(hal2, text="Umur:").pack()
age_entry = ttk.Entry(hal2)
age_entry.pack()


ttk.Label(hal2, text="Rute Bus:").pack()
rute_combo = ttk.Combobox(
    hal2, 
    values=["Bandung - Jakarta", "Jakarta - Surabaya", "Depok - Bogor"]
)
rute_combo.pack()


ttk.Label(hal2, text="Fasilitas Tambahan:").pack()
ac = tk.BooleanVar()
bantal = tk.BooleanVar()
selimut = tk.BooleanVar()

ttk.Checkbutton(hal2, text="AC +10k", variable=ac).pack()
ttk.Checkbutton(hal2, text="Bantal +5k", variable=bantal).pack()
ttk.Checkbutton(hal2, text="Selimut +7k", variable=selimut).pack()

ttk.Label(hal2, text="Jumlah Ticket:").pack()
ticket_spin = tk.Spinbox(hal2, from_=1, to=10, width=5)
ticket_spin.pack()



def save_data():
    name = name_entry.get()
    rute = rute_combo.get()
    umur = age_entry.get()
    jumlah = int(ticket_spin.get())
    fasilitas = []

    if ac.get(): fasilitas.append("AC")
    if bantal.get(): fasilitas.append("Bantal")
    if selimut.get(): fasilitas.append("Selimut")

    if not name or not rute or not umur:
        return

    data_list.append({
        "nama": name,
        "rute": rute,
        "umur": umur,
        "jumlah": jumlah,
        "fasilitas": fasilitas
    })

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    rute_combo.set("")
    ticket_spin.delete(0, tk.END)
    ticket_spin.insert(0, 1)
    ac.set(False); bantal.set(False); selimut.set(False)

ttk.Button(hal2, text="SIMPAN", command=save_data).pack(pady=5)
ttk.Button(hal2, text="Cari Data", command=page3).pack(pady=5)
ttk.Button(hal2, text="Lihat Semua Data", command=page4).pack(pady=5)
ttk.Button(hal2, text="Checkout", command=page5).pack(pady=5)

ttk.Label(hal3, text="CARI DATA", font=("", 20)).pack(pady=10)

tree3 = ttk.Treeview(hal3, columns=("nama","rute","umur","jumlah","fasilitas"), show="headings")
tree3.heading("nama", text="Nama")
tree3.heading("rute", text="Rute")
tree3.heading("umur", text="Umur")
tree3.heading("jumlah", text="Ticket")
tree3.heading("fasilitas", text="Fasilitas")
tree3.pack(pady=10)

search_entry = ttk.Entry(hal3)
search_entry.pack(pady=5)

def search_data():
    name = search_entry.get()
    for i in tree3.get_children():
        tree3.delete(i)

    for d in data_list:
        if d["nama"].lower() == name.lower():
            tree3.insert("", tk.END, values=(
                d["nama"], d["rute"], d["umur"], d["jumlah"], ", ".join(d["fasilitas"])
            ))

ttk.Button(hal3, text="Cari", command=search_data).pack()
ttk.Button(hal3, text="Kembali", command=page2).pack(pady=10)

ttk.Label(hal4, text="SEMUA DATA", font=("", 20)).pack(pady=10)

tree4 = ttk.Treeview(hal4, columns=("nama","rute","umur","jumlah","fasilitas"), show="headings")
tree4.heading("nama", text="Nama")
tree4.heading("rute", text="Rute")
tree4.heading("umur", text="Umur")
tree4.heading("jumlah", text="Ticket")
tree4.heading("fasilitas", text="Fasilitas")
tree4.pack(pady=10)

def load_all():
    for i in tree4.get_children():
        tree4.delete(i)
    for d in data_list:
        tree4.insert("", tk.END, values=(
            d["nama"], d["rute"], d["umur"], d["jumlah"], ", ".join(d["fasilitas"])
        ))

load_all()

ttk.Button(hal4, text="Refresh", command=load_all).pack(pady=5)
ttk.Button(hal4, text="Kembali", command=page2).pack(pady=10)

ttk.Label(hal5, text="CHECKOUT", font=("", 20)).pack(pady=10)
checkout_lbl = ttk.Label(hal5, text="", font=("", 12))
checkout_lbl.pack(pady=10)

def checkout():
    total = 0
    text = ""

    for d in data_list:
        harga = d["jumlah"] * 50000

       
        extra = 0
        if "AC" in d["fasilitas"]: extra += 10000
        if "Bantal" in d["fasilitas"]: extra += 5000
        if "Selimut" in d["fasilitas"]: extra += 7000

        harga += extra
        total += harga

        text += (
            f"{d['nama']} - {d['rute']} - {d['jumlah']} ticket "
            f"+ fasilitas ({', '.join(d['fasilitas'])}) = Rp{harga}\n"
        )

    text += f"\nTOTAL AKHIR = Rp{total}"
    checkout_lbl.config(text=text)

ttk.Button(hal5, text="Hitung Total", command=checkout).pack(pady=5)
ttk.Button(hal5, text="Kembali", command=page2).pack(pady=5)


page1()
window.mainloop()
