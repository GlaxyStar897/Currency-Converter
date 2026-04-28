import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

class CurrencyConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Converter 2025")
        self.root.geometry("750x650")
        self.root.resizable(False, False)
        
        # === КУРСЫ ВАЛЮТ НА 2025 ГОД (прогноз) ===
        # Все курсы указаны относительно 1 USD
        self.exchange_rates = {
            "USD": 1.0000,  # Доллар США (базовый)
            "EUR": 0.9100,  # Евро
            "RUB": 97.5000,  # Российский рубль
            "GBP": 0.7850,   # Британский фунт
            "JPY": 148.2000, # Японская иена
            "CNY": 7.1500,   # Китайский юань
            "CAD": 1.3700,   # Канадский доллар
            "CHF": 0.8950,   # Швейцарский франк
            "AUD": 1.5200,   # Австралийский доллар
            "INR": 84.5000,  # Индийская рупия
            "BRL": 5.0500,   # Бразильский реал
            "TRY": 34.2000,  # Турецкая лира
            "KRW": 1330.00,  # Южнокорейская вона
            "KZT": 478.000,  # Казахстанский тенге
            "UZS": 12650.0   # Узбекский сум
        }
        
        # Файл для истории
        self.history_file = "conversion_history.json"
        
        # Список валют
        self.currencies = list(self.exchange_rates.keys())
        
        # Создание интерфейса
        self.create_widgets()
        
        # Загрузка истории
        self.load_history()
    
    def create_widgets(self):
        """Создание интерфейса"""
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок
        title = ttk.Label(main_frame, text="💱 Currency Converter 2025", 
                         font=("Arial", 20, "bold"))
        title.grid(row=0, column=0, columnspan=4, pady=(0, 20))
        
        # Левая панель - конвертер
        ttk.Label(main_frame, text="Сумма:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
        self.amount_entry = ttk.Entry(main_frame, font=("Arial", 14), width=15)
        self.amount_entry.grid(row=1, column=1, pady=5, padx=(0, 10))
        self.amount_entry.bind('<Return>', lambda e: self.convert_currency())
        
        ttk.Label(main_frame, text="Из валюты:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)
        self.from_currency = ttk.Combobox(main_frame, values=self.currencies, 
                                         font=("Arial", 12), width=12, state="readonly")
        self.from_currency.set("USD")
        self.from_currency.grid(row=2, column=1, pady=5, padx=(0, 10))
        
        ttk.Label(main_frame, text="В валюту:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", pady=5)
        self.to_currency = ttk.Combobox(main_frame, values=self.currencies, 
                                       font=("Arial", 12), width=12, state="readonly")
        self.to_currency.set("EUR")
        self.to_currency.grid(row=3, column=1, pady=5, padx=(0, 10))
        
        # Кнопка конвертации
        self.convert_btn = ttk.Button(main_frame, text="🔄 Конвертировать", 
                                     command=self.convert_currency, width=20)
        self.convert_btn.grid(row=4, column=0, columnspan=2, pady=15)
        
        # Результат
        self.result_label = ttk.Label(main_frame, text="", font=("Arial", 16, "bold"), 
                                     foreground="#2E86C1")
        self.result_label.grid(row=5, column=0, columnspan=2, pady=10)
        
        # Курс
        self.rate_label = ttk.Label(main_frame, text="", font=("Arial", 10), 
                                   foreground="gray")
        self.rate_label.grid(row=6, column=0, columnspan=2, pady=5)
        
        # Правая панель - история
        ttk.Label(main_frame, text="📜 История конвертаций", 
                 font=("Arial", 12, "bold")).grid(row=0, column=2, columnspan=2, 
                                                  padx=(20, 0), pady=(0, 10), sticky="w")
