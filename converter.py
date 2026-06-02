import tkinter as tk
from tkinter import ttk, messagebox

def convert():
    try:
        temp = float(entry_temp.get())
        from_u = combo_from.get()
        to_u = combo_to.get()

        # Math Logic
        c = temp if from_u == 'Celsius' else (temp - 32) * 5/9 if from_u == 'Fahrenheit' else temp - 273.15
        res = c if to_u == 'Celsius' else (c * 9/5) + 32 if to_u == 'Fahrenheit' else c + 273.15

        label_result.config(text=f"{res:.2f} °{to_u[0]}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

# Function to close the app
def exit_app():
    root.destroy()

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("350x500") # Increased height slightly for the new button
root.configure(bg="#2c3e50")

# Input Section
tk.Label(root, text="Converter", font=("Arial", 18, "bold"), bg="#2c3e50", fg="white").pack(pady=20)

tk.Label(root, text="Temperature Value", bg="#2c3e50", fg="white").pack()
entry_temp = tk.Entry(root, font=("Arial", 12), justify="center", bg="white", fg="black")
entry_temp.pack(pady=5)

tk.Label(root, text="From", bg="#2c3e50", fg="white").pack(pady=(10,0))
combo_from = ttk.Combobox(root, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_from.current(0)
combo_from.pack()

tk.Label(root, text="To", bg="#2c3e50", fg="white").pack(pady=(10,0))
combo_to = ttk.Combobox(root, values=["Celsius", "Fahrenheit", "Kelvin"], state="readonly")
combo_to.current(1)
combo_to.pack()

# Conversion Button
btn_convert = tk.Button(root, text="CONVERT", command=convert, bg="#89b4fa", fg="black", 
                        font=("Arial", 10, "bold"), relief="flat", width=20)
btn_convert.pack(pady=20)

# EXIT Button
btn_exit = tk.Button(root, text="EXIT", command=exit_app, bg="#ff7675", fg="white", 
                     font=("Arial", 10, "bold"), relief="flat", width=20)
btn_exit.pack(pady=(0, 20))

# Result
label_result = tk.Label(root, text="--", font=("Arial", 24, "bold"), bg="#2c3e50", fg="white")
label_result.pack()

root.mainloop()