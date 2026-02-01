from tkcalendar import Calendar
import tkinter as tk
import datetime
from tkinter import ttk, messagebox
from database import (
    create_table, add_record, get_all_records,
    delete_record, update_record, get_statistics, get_filtered_records
)
from statistics import show_expense_chart

class DatePicker(tk.Toplevel):
    def __init__(self, master, initial_date=None, callback=None):
        super().__init__(master)
        self.callback = callback
        self.title("Vybrať dátum")
        self.geometry("300x300")
        self.resizable(False, False)
        center_window(self) 

        self.transient(master)   # viazané na rodiča
        self.grab_set()          # MODÁLNE okno

        self.configure(bg="#2b2b2b")

        self.cal = Calendar(
            self,
            selectmode="day",
            date_pattern="yyyy-mm-dd",
            background="#2b2b2b",
            foreground="white",
            headersbackground="#1c1c1c",
            headersforeground="white",
            selectbackground="#555555",
            selectforeground="white"
        )
        self.cal.pack(padx=10, pady=10)

        if initial_date:
            self.cal.selection_set(initial_date)

        ttk.Button(self, text="OK", command=self.on_ok).pack(pady=5)

    def on_ok(self):
        date = self.cal.get_date()
        if self.callback:
            self.callback(date)
        self.destroy()


# Pridať záznam - edit okno
class AddEditRecordWindow(tk.Toplevel):
    def __init__(self, master, record=None):
        super().__init__(master)
        self.configure(bg="#2b2b2b")
        self.master = master
        self.record = record
        self.title("Pridať záznam" if record is None else "Upraviť záznam")
        self.geometry("350x350")
        center_window(self) 

        # Typ
        ttk.Label(self, text="Typ").pack(pady=5)
        self.typ = ttk.Combobox(self, values=["príjem", "výdavok"], state="readonly")
        self.typ.pack()
        if record: self.typ.set(record[1])

        # Suma
        ttk.Label(self, text="Suma").pack(pady=5)
        self.suma = ttk.Entry(self)
        self.suma.pack()
        if record: self.suma.insert(0, record[2])

        # Kategória
        values=["Šport","Zábava","Potraviny","Cestovanie","Auto","Paušál","Reštaurácie","Zdravie","Oblečenie","Úspory","Ostatné"]
        ttk.Label(self, text="Kategória").pack(pady=5)
        self.kategoria = ttk.Combobox(self, values=values , state="readonly")
        self.kategoria.pack()
        
        if record: self.kategoria.insert(0, record[3])
        if record is not None:
            if record[3] in values:
                self.kategoria.current(values.index(record[3]))
        

        # Dátum
        self.datum_var = tk.StringVar()

        ttk.Label(self, text="Dátum").pack(pady=5)

        datum_frame = ttk.Frame(self)
        datum_frame.pack()

        self.datum_entry = ttk.Entry(datum_frame, textvariable=self.datum_var, state="readonly", width=15)
        self.datum_entry.pack(side=tk.LEFT, padx=5)

        ttk.Button(
            datum_frame,
            text="📅",
            command=self.open_date_picker
        ).pack(side=tk.LEFT)

        if record: self.datum_var.set(record[4])

        # Poznámka
        ttk.Label(self, text="Poznámka").pack(pady=5)
        self.poznamka = ttk.Entry(self)
        self.poznamka.pack()
        if record: self.poznamka.insert(0, record[5])

        # Tlačidlo
        ttk.Button(self, text="Uložiť", command=self.save).pack(pady=15)

    def open_date_picker(self):
        def set_date(date):
            self.datum_var.set(date)
        if self.datum_var.get():
            initial = self.datum_var.get()
        else:
            initial = datetime.date.today().strftime("%Y-%m-%d")
        DatePicker(self, initial_date=initial, callback=set_date)

    def save(self):
        try:
            if self.record:
                if self.typ.get().__eq__("príjem"):
                    update_record(
                        self.record[0],
                        self.typ.get(),
                        float(self.suma.get()),
                        "",
                        self.datum_var.get(),
                        self.poznamka.get()
                    )
                else:
                    update_record(
                        self.record[0],
                        self.typ.get(),
                        float(self.suma.get()),
                        self.kategoria.get(),
                        self.datum_var.get(),
                        self.poznamka.get()
                    )
                self.master.status.set("Záznam upravený")
            else:
                if self.typ.get().__eq__("príjem"):
                    add_record(
                        self.typ.get(),
                        float(self.suma.get()),
                        "",
                        self.datum_var.get(),
                        self.poznamka.get()
                    )
                else:
                    add_record(
                        self.typ.get(),
                        float(self.suma.get()),
                        self.kategoria.get(),
                        self.datum_var.get(),
                        self.poznamka.get()
                    )
                self.master.status.set("Pridaný nový záznam")
            self.master.load_data()
            self.destroy()
        except ValueError:
            messagebox.showerror("Chyba", "Suma musí byť číslo")


# Hlavná aplikácia
class FinanceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Správca osobných financií")
        self.geometry("900x600")
        center_window(self) 

        create_table()  # inicializácia DB

        # ---------- Tmavý režim ----------
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TLabel", background="#2b2b2b", foreground="#ffffff")
        style.configure("TButton", background="#444444", foreground="#ffffff")
        style.configure("TFrame", background="#2b2b2b")
        style.configure("Treeview.Heading",
                background="#282626",  # tmavé pozadie
                foreground="#ffffff",  # biely text
                relief="groove")         
        self.configure(bg="#2b2b2b")

        style.configure("Treeview",
                        background="#3c3f41",
                        foreground="#ffffff",
                        fieldbackground="#3c3f41",
                        rowheight=25,
                        )
        style.configure("Vertical.TScrollbar",
                gripcount=0,
                background="#444444",
                darkcolor="#444444",
                lightcolor="#444444",
                troughcolor="#2b2b2b",
                bordercolor="#2b2b2b",
                arrowcolor="#000000")
        style.map("Treeview",
            background=[("selected", "#6a6e73")],
            foreground=[("selected", "#ffffff")]
        )

        style.map("Vertical.TScrollbar",
            background=[("selected", "#6a6e73")],
            foreground=[("selected", "#ffffff")]

        )
        
        style.map("TButton",
            background=[("active", "#555555"), ("pressed", "#333333")],
            foreground=[("active", "#ffffff")]
        )

        style.map("Treeview",
            background=[("selected", "#6a6e73")],
            foreground=[("selected", "#ffffff")]
        )

        style.map("Treeview.Heading",
            background=[("active", "#555555"), ("pressed", "#333333")],
            foreground=[("active", "#ffffff")]    

        )

        style.map("TCombobox",
            fieldbackground=[("active", "#3c3f41"), ("focus", "#3c3f41")],
            foreground=[("active", "#ffffff"), ("focus", "#ffffff")]
        )

        style.map("TEntry",
            fieldbackground=[("active", "#3c3f41"), ("focus", "#3c3f41")],
            foreground=[("active", "#ffffff"), ("focus", "#ffffff")]
        )

        # ---------- Ovládacie prvky ----------
        control_frame = ttk.Frame(self)
        control_frame.pack(pady=5)

        ttk.Button(control_frame, text="➕ Pridať záznam", command=self.open_add)\
            .pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="📊 Štatistika", command=self.show_statistics)\
            .pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="📊 Graf výdavkov", command=self.show_chart)\
            .pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="❌ Ukončiť", command=self.quit)\
            .pack(side=tk.LEFT, padx=5)
        


        # ---------- Filtre ----------
        filter_frame = ttk.Frame(self)
        filter_frame.pack(pady=5, fill=tk.X, padx=10)
        ttk.Label(filter_frame, text="Typ:").pack(side=tk.LEFT)
        self.typ_filter = ttk.Combobox(filter_frame, values=["všetko", "príjem", "výdavok"], width=10)
        self.typ_filter.set("všetko")
        self.typ_filter.pack(side=tk.LEFT, padx=5)

        values=["všetko","Šport","Zábava","Potraviny","Cestovanie","Auto","Paušál","Reštaurácie","Zdravie","Oblečenie","Úspory","Ostatné"]
        ttk.Label(filter_frame, text="Kategória:").pack(side=tk.LEFT)
        self.kategoria_filter = ttk.Combobox(filter_frame,values=values,state="readonly", width=15)
        self.kategoria_filter.set("všetko")
        self.kategoria_filter.pack(side=tk.LEFT, padx=5)

        self.month_var = tk.StringVar()
        self.months = [
            "všetko","01 - Január", "02 - Február", "03 - Marec", "04 - Apríl",
            "05 - Máj", "06 - Jún", "07 - Júl", "08 - August",
            "09 - September", "10 - Október", "11 - November", "12 - December"
        ]

        self.month_cb = ttk.Combobox(
            filter_frame,
            values=self.months,
            textvariable=self.month_var,
            state="readonly",
            width=18
        )
        self.month_cb.pack(side=tk.LEFT,padx=5)
        current_month = datetime.date.today().strftime("%m")
        self.month_cb.set(self.months[int(current_month) - 1])

        self.current_year = datetime.date.today().strftime("%Y")
        self.year_sb = ttk.Spinbox(
            filter_frame,
            from_=2000, to=int(self.current_year),
            width=9
        )
        self.year_sb.pack(side=tk.LEFT, padx=5)
        self.year_sb.set(int(self.current_year))
        
        ttk.Button(filter_frame, text="Filtrovať", command=self.apply_filter).pack(side=tk.LEFT, padx=5)
        ttk.Button(filter_frame, text="Reset", command=self.reset).pack(side=tk.LEFT, padx=5)
        ttk.Button(filter_frame, text="Vymazať vybraný záznam", command=self.delete_selected).pack(side=tk.RIGHT)

        # ---------- Tabuľka ----------
        columns = ("id", "typ", "suma", "kategoria", "datum", "poznamka")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
        # Nastavené šírky
        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("typ", width=80, anchor=tk.CENTER)
        self.tree.column("suma", width=100, anchor=tk.CENTER)
        self.tree.column("kategoria", width=120, anchor=tk.CENTER)
        self.tree.column("datum", width=100, anchor=tk.CENTER)
        self.tree.column("poznamka", width=250, anchor=tk.W)

        # Tagy pre farebné zvýraznenie
        self.tree.tag_configure("prijem", background="#4b9e4b", foreground="#000500")
        self.tree.tag_configure("vydavok", background="#bd5c5c", foreground="#000500")
        self.tree.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview, style="Vertical.TScrollbar")
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Dvojklik na edit
        self.tree.bind("<Double-1>", self.on_double_click)

        # ---------- Status bar ----------
        self.status = tk.StringVar()
        self.status.set("Vitajte v správcovi financií")
        status_bar = ttk.Label(self, textvariable=self.status, relief=tk.SUNKEN,
                               anchor=tk.W, padding=2)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # Načítanie dát
        self.load_data()

    # ---------- Funkcie ----------
    def reset(self):
        self.load_data()
        self.typ_filter.set("všetko")
        self.kategoria_filter.set("všetko")
        self.month_cb.set(self.months[int(datetime.date.today().strftime("%m")) - 1])
        self.year_sb.set(int(self.current_year))
        

    def load_data(self):
        from database import get_all_records
        self.tree.delete(*self.tree.get_children())
        for record in get_all_records():
            tag = "prijem" if record[1] == "príjem" else "vydavok"
            self.tree.insert("", tk.END, values=record, tags=(tag,))
        
    

    def apply_filter(self):
        from database import get_filtered_records
        selected = self.month_cb.get()
        mesiac = selected.split(" - ")[0]
        records = get_filtered_records(self.typ_filter.get(), self.kategoria_filter.get(), mesiac, self.year_sb.get())
        self.tree.delete(*self.tree.get_children())
        for record in records:
            tag = "prijem" if record[1] == "príjem" else "vydavok"
            self.tree.insert("", tk.END, values=record, tags=(tag,))

    def open_add(self):
        AddEditRecordWindow(self)

    def on_double_click(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        item = self.tree.item(selected[0])
        record = item["values"]
        AddEditRecordWindow(self, record)

    def show_statistics(self):
        selected = self.month_cb.get()
        mesiac = selected.split(" - ")[0]
        stats = get_statistics(self.year_sb.get(), mesiac)
        messagebox.showinfo("Štatistika", f"Príjem: {stats['príjem']} €\nVýdavok: {stats['výdavok']} €\nRozdiel: {stats['rozdiel']} €")
        self.status.set("Zobrazená štatistika")

    def show_chart(self):
        from database import get_expenses_by_category
        selected = self.month_cb.get()
        mesiac = selected.split(" - ")[0]
        data = get_expenses_by_category(self.year_sb.get(), mesiac)
        show_expense_chart(data)
        self.status.set("Zobrazený graf výdavkov")
        
    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        record_id = item["values"][0]

        from database import delete_record
        delete_record(record_id)

        self.load_data()

def center_window(window):
    window.update_idletasks()

    width = window.winfo_width()
    height = window.winfo_height()

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")