import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime

FILE_NAME = "gym_records.csv"

class GymManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Gym Management System")
        self.root.geometry("1150x650")
        self.root.configure(bg="#1e1e2f")

        style = ttk.Style()
        style.theme_use("default")

        # ---------- SIDEBAR ----------
        sidebar = tk.Frame(root, bg="#111827", width=220)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar, text="💪 GYM PANEL", bg="#111827",
                 fg="white", font=("Segoe UI", 16, "bold")).pack(pady=20)

        tk.Button(sidebar, text="Add Member", bg="#22c55e", fg="white",
                  width=18, command=self.save_record).pack(pady=10)

        tk.Button(sidebar, text="Refresh", bg="#3b82f6", fg="white",
                  width=18, command=self.load_records).pack(pady=10)

        tk.Button(sidebar, text="Delete Selected", bg="#f59e0b", fg="white",
                  width=18, command=self.delete_record).pack(pady=10)

        tk.Button(sidebar, text="Clear Fields", bg="#ef4444", fg="white",
                  width=18, command=self.clear_fields).pack(pady=10)

        tk.Button(sidebar, text="Reset Data", bg="#dc2626", fg="white",
                  width=18, command=self.reset_data).pack(pady=10)

        # ---------- MAIN ----------
        main = tk.Frame(root, bg="#1e1e2f")
        main.pack(side="right", fill="both", expand=True)

        form = tk.Frame(main, bg="#2b2b3c")
        form.pack(padx=20, pady=20, fill="x")

        labels = ["Member Name", "Membership Type", "Duration", "Fees", "Contact"]

        for i, text in enumerate(labels):
            tk.Label(form, text=text, bg="#2b2b3c", fg="white").grid(
                row=i, column=0, padx=10, pady=8, sticky="w")

        self.name = tk.Entry(form)
        self.name.grid(row=0, column=1)

        self.type = ttk.Combobox(form, values=["Silver", "Gold", "Platinum"])
        self.type.grid(row=1, column=1)

        self.duration = ttk.Combobox(form, values=["1 Month", "3 Months", "6 Months", "1 Year"])
        self.duration.grid(row=2, column=1)

        self.fees = tk.Entry(form)
        self.fees.grid(row=3, column=1)

        self.contact = tk.Entry(form)
        self.contact.grid(row=4, column=1)

        # ---------- TABLE ----------
        table_frame = tk.Frame(main)
        table_frame.pack(padx=20, pady=10, fill="both", expand=True)

        cols = ("Date", "Name", "Type", "Duration", "Fees", "Contact")

        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=150)

        self.tree.pack(fill="both", expand=True)

        self.create_file()
        self.load_records()

    # ---------- FILE ----------
    def create_file(self):
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Date", "Name", "Type", "Duration", "Fees", "Contact"])

    # ---------- SAVE ----------
    def save_record(self):
        data = [
            self.name.get(),
            self.type.get(),
            self.duration.get(),
            self.fees.get(),
            self.contact.get()
        ]

        if not all(data):
            messagebox.showerror("Error", "Fill all fields")
            return

        row = [datetime.now().strftime("%d-%m-%Y %H:%M")] + data

        with open(FILE_NAME, "a", newline="") as f:
            csv.writer(f).writerow(row)

        messagebox.showinfo("Success", "Member Added")
        self.load_records()
        self.clear_fields()

    # ---------- LOAD ----------
    def load_records(self):
        self.tree.delete(*self.tree.get_children())

        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                self.tree.insert("", "end", values=row)

    # ---------- DELETE ----------
    def delete_record(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a record")
            return

        values = self.tree.item(selected)["values"]
        self.tree.delete(selected)

        rows = []

        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            header = next(reader)
            for row in reader:
                if row != values:
                    rows.append(row)

        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)

        messagebox.showinfo("Deleted", "Record removed")

    # ---------- CLEAR ----------
    def clear_fields(self):
        self.name.delete(0, tk.END)
        self.type.set("")
        self.duration.set("")
        self.fees.delete(0, tk.END)
        self.contact.delete(0, tk.END)

    # ---------- RESET ----------
    def reset_data(self):
        confirm = messagebox.askyesno("Warning", "Delete ALL data?")
        if confirm:
            with open(FILE_NAME, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Date", "Name", "Type", "Duration", "Fees", "Contact"])
            self.load_records()

if __name__ == "__main__":
    root = tk.Tk()
    app = GymManagementSystem(root)
    root.mainloop()
