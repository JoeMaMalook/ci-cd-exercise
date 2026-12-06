import tkinter as tk
from tkinter import messagebox
from main import SalaryCalc


class gui:
    def __init__(self):
        pass

    @staticmethod
    def on_calculate():
        try:
            rate = float(entry_rate.get())
            hours = float(entry_hours.get())
            exp = float(entry_exp.get())

            calc = SalaryCalc(rate, exp, hours)
            net = calc.calculate_net()
            table_str = calc.create_table().to_string(index=False)

            result_label.config(text=f"Cleaned Salary: {net}\n\n{table_str}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers.")


if __name__ == '__main__':
    root = tk.Tk()
    root.title("Salary Calculator")
    root.geometry("350x380")
    tk.Label(root, text="Hourly Rate:").pack(pady=(15, 2))
    entry_rate = tk.Entry(root)
    entry_rate.pack()
    tk.Label(root, text="Hours in Month:").pack(pady=(10, 2))
    entry_hours = tk.Entry(root)
    entry_hours.pack()
    tk.Label(root, text="Monthly Expenses:").pack(pady=(10, 2))
    entry_exp = tk.Entry(root)
    entry_exp.pack()
    tk.Button(root, text="Calculate", command=gui.on_calculate).pack(pady=15)
    result_label = tk.Label(
        root, text="", font=("Courier", 10), justify="left"
    )
    result_label.pack(pady=10)
    root.mainloop()
    