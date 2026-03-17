import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
import json
import os

class OrderManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Менеджер заказов")
        self.root.geometry("800x600")
        
        # Файл для хранения заказов
        self.data_file = "orders.json"
        self.orders = self.load_orders()
        
        self.create_widgets()
        self.update_orders_list()
    
    def create_widgets(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Фрейм для ввода данных
        input_frame = ttk.LabelFrame(main_frame, text="Добавить заказ", padding="10")
        input_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Поле для номера заказа
        ttk.Label(input_frame, text="Номер заказа:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.order_number = ttk.Entry(input_frame, width=20)
        self.order_number.grid(row=0, column=1, padx=5, pady=5)
        
        # Поле для суммы
        ttk.Label(input_frame, text="Сумма заказа:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.order_amount = ttk.Entry(input_frame, width=20)
        self.order_amount.grid(row=0, column=3, padx=5, pady=5)
        
        # Календарь для выбора даты
        ttk.Label(input_frame, text="Дата:").grid(row=0, column=4, sticky=tk.W, padx=5)
        self.order_date = DateEntry(input_frame, width=12, background='darkblue',
                                    foreground='white', borderwidth=2,
                                    date_pattern='yyyy-mm-dd')
        self.order_date.grid(row=0, column=5, padx=5, pady=5)
        
        # Кнопка добавления
        ttk.Button(input_frame, text="Добавить заказ", 
                  command=self.add_order).grid(row=0, column=6, padx=10)
        
        # Фрейм для фильтрации по дате
        filter_frame = ttk.LabelFrame(main_frame, text="Фильтр по дате", padding="10")
        filter_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(filter_frame, text="Выберите дату:").grid(row=0, column=0, padx=5)
        self.filter_date = DateEntry(filter_frame, width=12, background='darkblue',
                                    foreground='white', borderwidth=2,
                                    date_pattern='yyyy-mm-dd')
        self.filter_date.grid(row=0, column=1, padx=5)
        
        ttk.Button(filter_frame, text="Показать заказы за этот день",
                  command=self.filter_by_date).grid(row=0, column=2, padx=10)
        
        ttk.Button(filter_frame, text="Сбросить фильтр",
                  command=self.reset_filter).grid(row=0, column=3, padx=10)
        
        # Фрейм для статистики
        stats_frame = ttk.LabelFrame(main_frame, text="Статистика", padding="10")
        stats_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.stats_label = ttk.Label(stats_frame, text="Всего заказов: 0")
        self.stats_label.grid(row=0, column=0, padx=10)
        
        self.total_amount_label = ttk.Label(stats_frame, text="Общая сумма: 0 руб.")
        self.total_amount_label.grid(row=0, column=1, padx=10)
        
        # Таблица с заказами
        columns = ('number', 'amount', 'date')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=15)
        
        self.tree.heading('number', text='Номер заказа')
        self.tree.heading('amount', text='Сумма')
        self.tree.heading('date', text='Дата')
        
        self.tree.column('number', width=200)
        self.tree.column('amount', width=150)
        self.tree.column('date', width=150)
        
        self.tree.grid(row=3, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Скроллбар для таблицы
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=3, column=2, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Кнопка удаления
        ttk.Button(main_frame, text="Удалить выбранный заказ",
                  command=self.delete_order).grid(row=4, column=0, pady=10)
        
        # Кнопка очистки всех заказов
        ttk.Button(main_frame, text="Очистить все заказы",
                  command=self.clear_all_orders).grid(row=4, column=1, pady=10)
        
        # Настройка весов для адаптивного интерфейса
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
    
    def load_orders(self):
        """Загрузка заказов из файла"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_orders(self):
        """Сохранение заказов в файл"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.orders, f, ensure_ascii=False, indent=2)
    
    def add_order(self):
        """Добавление нового заказа"""
        number = self.order_number.get().strip()
        amount = self.order_amount.get().strip()
        date = self.order_date.get()
        
        if not number or not amount:
            messagebox.showwarning("Предупреждение", "Заполните все поля!")
            return
        
        try:
            amount = float(amount)
        except ValueError:
            messagebox.showwarning("Предупреждение", "Сумма должна быть числом!")
            return
        
        order = {
            'number': number,
            'amount': amount,
            'date': date
        }
        
        self.orders.append(order)
        self.save_orders()
        self.update_orders_list()
        
        # Очистка полей
        self.order_number.delete(0, tk.END)
        self.order_amount.delete(0, tk.END)
        
        messagebox.showinfo("Успех", "Заказ добавлен!")
    
    def update_orders_list(self, filtered_orders=None):
        """Обновление списка заказов в таблице"""
        # Очистка таблицы
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        orders_to_show = filtered_orders if filtered_orders is not None else self.orders
        
        # Сортировка по дате (новые сверху)
        sorted_orders = sorted(orders_to_show, key=lambda x: x['date'], reverse=True)
        
        for order in sorted_orders:
            self.tree.insert('', tk.END, values=(
                order['number'],
                f"{order['amount']:.2f}",
                order['date']
            ))
        
        # Обновление статистики
        total_orders = len(orders_to_show)
        total_amount = sum(order['amount'] for order in orders_to_show)
        
        self.stats_label.config(text=f"Всего заказов: {total_orders}")
        self.total_amount_label.config(text=f"Общая сумма: {total_amount:.2f} руб.")
    
    def filter_by_date(self):
        """Фильтрация заказов по выбранной дате"""
        selected_date = self.filter_date.get()
        filtered_orders = [order for order in self.orders if order['date'] == selected_date]
        
        if not filtered_orders:
            messagebox.showinfo("Информация", f"На {selected_date} заказов нет")
        
        self.update_orders_list(filtered_orders)
    
    def reset_filter(self):
        """Сброс фильтра"""
        self.update_orders_list()
    
    def delete_order(self):
        """Удаление выбранного заказа"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Предупреждение", "Выберите заказ для удаления!")
            return
        
        # Получаем данные выбранного заказа
        order_values = self.tree.item(selected_item[0])['values']
        
        # Находим и удаляем заказ из списка
        for i, order in enumerate(self.orders):
            if (order['number'] == order_values[0] and 
                float(order['amount']) == float(order_values[1]) and 
                order['date'] == order_values[2]):
                del self.orders[i]
                break
        
        self.save_orders()
        self.update_orders_list()
        messagebox.showinfo("Успех", "Заказ удален!")
    
    def clear_all_orders(self):
        """Очистка всех заказов"""
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить все заказы?"):
            self.orders = []
            self.save_orders()
            self.update_orders_list()
            messagebox.showinfo("Успех", "Все заказы удалены!")

def main():
    root = tk.Tk()
    app = OrderManager(root)
    root.mainloop()

if __name__ == "__main__":
    main()