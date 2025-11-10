import tkinter as tk
from tkinter import ttk, messagebox


class AdminTool:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Административная утилита")
        self.root.geometry("400x300")

        # Создание элементов
        self.create_widgets()

    def create_widgets(self):
        # Кнопка
        self.btn_scan = ttk.Button(self.root, text="Сканировать сеть",
                                   command=self.scan_network)
        self.btn_scan.pack(pady=10)

        # Поле ввода
        self.entry = ttk.Entry(self.root, width=30)
        self.entry.pack(pady=5)
        self.entry.insert(0, "Введите IP адрес...")

        # Текстовое поле
        self.text_area = tk.Text(self.root, height=10)
        self.text_area.pack(fill='both', expand=True, padx=10, pady=5)

    def scan_network(self):
        messagebox.showinfo("Информация", "Сканирование сети...")
        self.text_area.insert('end', "Результаты сканирования...\n")


if __name__ == "__main__":
    app = AdminTool()
    app.root.mainloop()