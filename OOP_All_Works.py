"""Все практические работы 1-8 на Python. Запуск: python OOP_All_Works.py.
Собрано tools/build_standalone.py из модулей проекта; исходные модули находятся в архиве.
"""


# ==================== common.py ====================

"""Общие элементы оформления Tkinter. Модели от интерфейса не зависят."""

import tkinter as tk
from tkinter import ttk

BG = "#f3f6fb"
INK = "#20324b"
BLUE = "#236db5"


def configure_style(root: tk.Tk) -> None:
    root.configure(background=BG)
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", font=("DejaVu Sans", 11), background=BG)
    style.configure("TFrame", background=BG)
    style.configure("TLabel", foreground=INK, padding=2)
    style.configure("Title.TLabel", font=("DejaVu Sans", 22, "bold"), foreground=INK)
    style.configure("Result.TLabel", font=("DejaVu Sans", 20, "bold"), foreground=BLUE)
    style.configure("TButton", padding=(13, 8))
    style.configure("TNotebook.Tab", padding=(13, 9))
    style.configure("Treeview", font=("DejaVu Sans", 11), rowheight=26, background="white", fieldbackground="white")
    style.configure("Treeview.Heading", font=("DejaVu Sans", 11, "bold"), padding=6)
    style.configure("TLabelframe", padding=12)
    style.configure("TLabelframe.Label", font=("DejaVu Sans", 12, "bold"), foreground=BLUE)


class Page(ttk.Frame):
    def __init__(self, parent: tk.Widget, number: int, title: str, subtitle: str):
        super().__init__(parent, padding=20)
        ttk.Label(self, text=f"{number:02d} / {title}", style="Title.TLabel").pack(anchor="w")
        ttk.Label(self, text=subtitle, wraplength=990).pack(anchor="w", pady=(6, 18))
        self.status = tk.StringVar(value="Готово к работе.")
        ttk.Label(self, textvariable=self.status, wraplength=990).pack(side="bottom", anchor="w", fill="x", pady=(14, 0))
        self.body = ttk.Frame(self)
        self.body.pack(fill="both", expand=True)


def row(parent: tk.Widget) -> ttk.Frame:
    frame = ttk.Frame(parent)
    frame.pack(fill="x", pady=(0, 12))
    return frame


# ==================== task01.py ====================

"""Работа 1: объекты, сортировка и запись массива в CSV."""

from dataclasses import dataclass
from pathlib import Path
import csv
import tkinter as tk
from tkinter import ttk


@dataclass(frozen=True)
class Student:
    name: str
    age: int
    average_grade: float
    scholarship: bool


class StudentRepository:
    FIELDS = {"Имя": "name", "Возраст": "age", "Средний балл": "average_grade", "Стипендия": "scholarship"}

    def __init__(self):
        self._students = (
            Student("Анна Смирнова", 19, 4.8, True), Student("Иван Петров", 20, 4.1, False),
            Student("Мария Соколова", 18, 4.9, True), Student("Дмитрий Волков", 21, 3.7, False),
            Student("Елена Кузнецова", 20, 4.6, True), Student("Алексей Попов", 19, 3.9, False),
            Student("Ольга Морозова", 22, 4.7, True), Student("Никита Орлов", 18, 4.2, False),
            Student("Софья Лебедева", 21, 5.0, True), Student("Артём Новиков", 20, 4.4, True),
            Student("Виктория Павлова", 19, 4.3, False), Student("Кирилл Фёдоров", 22, 3.8, False),
            Student("Полина Белова", 18, 4.5, True), Student("Максим Егоров", 21, 4.0, False),
            Student("Дарья Васильева", 20, 4.9, True),
        )

    def all(self) -> list[Student]:
        return list(self._students)

    def sorted_by(self, field: str, descending: bool = False) -> list[Student]:
        if field not in self.FIELDS:
            raise ValueError("Неизвестное поле сортировки")
        attribute = self.FIELDS[field]
        return sorted(self._students, key=lambda s: (getattr(s, attribute), s.name), reverse=descending)

    def export_csv(self, path: Path, students: list[Student]) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream, delimiter=";")
            writer.writerow(self.FIELDS)
            writer.writerows((s.name, s.age, f"{s.average_grade:.1f}", "да" if s.scholarship else "нет") for s in students)


class Task01Page(Page):
    def __init__(self, parent, export_dir: Path):
        super().__init__(parent, 1, "Массив объектов", "15 студентов: str, int, float, bool. Сортировка по всем полям и экспорт текущего порядка.")
        self.repository = StudentRepository()
        self.export_dir = export_dir
        self.visible = self.repository.all()
        controls = row(self.body)
        self.field = tk.StringVar(value="Имя")
        self.descending = tk.BooleanVar(value=False)
        ttk.Combobox(controls, textvariable=self.field, values=list(self.repository.FIELDS), state="readonly", width=17).pack(side="left", padx=(0, 10))
        ttk.Checkbutton(controls, text="По убыванию", variable=self.descending).pack(side="left", padx=8)
        self.sort_button = ttk.Button(controls, text="Сортировать", command=self.sort)
        self.sort_button.pack(side="left", padx=8)
        ttk.Button(controls, text="Сброс", command=self.reset).pack(side="left", padx=8)
        self.export_button = ttk.Button(controls, text="Сохранить CSV", command=self.export)
        self.export_button.pack(side="left", padx=8)
        table_frame = ttk.Frame(self.body)
        table_frame.pack(fill="both", expand=True)
        self.table = ttk.Treeview(table_frame, columns=list(self.repository.FIELDS), show="headings", selectmode="browse")
        for field in self.repository.FIELDS:
            self.table.heading(field, text=field)
            self.table.column(field, width=350 if field == "Имя" else 150, anchor="w" if field == "Имя" else "center")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.refresh()

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for s in self.visible:
            self.table.insert("", "end", values=(s.name, s.age, f"{s.average_grade:.1f}", "Да" if s.scholarship else "Нет"))

    def sort(self):
        self.visible = self.repository.sorted_by(self.field.get(), self.descending.get())
        self.refresh()
        self.status.set(f"Сортировка: {self.field.get()}, {'по убыванию' if self.descending.get() else 'по возрастанию'}.")

    def reset(self):
        self.visible = self.repository.all()
        self.refresh()
        self.status.set("Восстановлен исходный порядок.")

    def export(self):
        try:
            self.repository.export_csv(self.export_dir / "students.csv", self.visible)
            self.status.set("Сохранено 15 строк в exports/students.csv (UTF-8).")
        except OSError as error:
            self.status.set(f"Не удалось записать файл: {error}")


# ==================== task02.py ====================

"""Работа 2: графический калькулятор стоимости кофе."""

from dataclasses import dataclass
from decimal import Decimal
import tkinter as tk
from tkinter import ttk


@dataclass(frozen=True)
class CoffeeOrder:
    coffee: str
    cups: int
    sugar: bool = False
    cream: bool = False


class CoffeeCalculator:
    PRICES = {"Эспрессо": Decimal("120.00"), "Американо": Decimal("150.00"), "Капучино": Decimal("190.00")}
    SUGAR = Decimal("10.00")
    CREAM = Decimal("30.00")

    def unit_price(self, order: CoffeeOrder) -> Decimal:
        if order.coffee not in self.PRICES:
            raise ValueError("Выберите вид кофе из списка.")
        if isinstance(order.cups, bool) or not isinstance(order.cups, int) or not 1 <= order.cups <= 100:
            raise ValueError("Количество чашек должно быть целым числом от 1 до 100.")
        return self.PRICES[order.coffee] + (self.SUGAR if order.sugar else 0) + (self.CREAM if order.cream else 0)

    def total(self, order: CoffeeOrder) -> Decimal:
        return self.unit_price(order) * order.cups


class Task02Page(Page):
    def __init__(self, parent):
        super().__init__(parent, 2, "Калькулятор кофе", "Расчёт через графический интерфейс: сорт кофе, количество, сахар и сливки.")
        self.calculator = CoffeeCalculator()
        form = ttk.LabelFrame(self.body, text="Заказ")
        form.pack(fill="x", pady=(0, 20))
        self.coffee = tk.StringVar(value="Эспрессо")
        self.cups = tk.StringVar(value="1")
        self.sugar = tk.BooleanVar(value=False)
        self.cream = tk.BooleanVar(value=False)
        ttk.Label(form, text="Вид кофе").grid(row=0, column=0, sticky="w", padx=12, pady=10)
        ttk.Combobox(form, textvariable=self.coffee, values=list(self.calculator.PRICES), state="readonly", width=22).grid(row=0, column=1, padx=12, pady=10)
        ttk.Label(form, text="Чашек (1-100)").grid(row=1, column=0, sticky="w", padx=12, pady=10)
        ttk.Spinbox(form, from_=1, to=100, textvariable=self.cups, width=23).grid(row=1, column=1, padx=12, pady=10)
        ttk.Checkbutton(form, text="Сахар (+10 руб. за чашку)", variable=self.sugar).grid(row=0, column=2, padx=30, pady=10, sticky="w")
        ttk.Checkbutton(form, text="Сливки (+30 руб. за чашку)", variable=self.cream).grid(row=1, column=2, padx=30, pady=10, sticky="w")
        self.calculate_button = ttk.Button(form, text="Рассчитать стоимость", command=self.calculate)
        self.calculate_button.grid(row=2, column=0, columnspan=3, sticky="w", padx=12, pady=12)
        self.result = tk.StringVar()
        self.details = tk.StringVar()
        ttk.Label(self.body, textvariable=self.result, style="Result.TLabel").pack(anchor="w", pady=12)
        ttk.Label(self.body, textvariable=self.details, wraplength=950).pack(anchor="w", pady=10)
        ttk.Label(self.body, text="Учебные цены: эспрессо 120 руб., американо 150 руб., капучино 190 руб.").pack(anchor="w", pady=12)
        self.calculate()

    def calculate(self):
        try:
            order = CoffeeOrder(self.coffee.get(), int(self.cups.get().strip()), self.sugar.get(), self.cream.get())
            unit = self.calculator.unit_price(order)
            self.result.set(f"Итого: {self.calculator.total(order):.2f} руб.")
            self.details.set(f"{order.cups} × {unit:.2f} руб. за чашку. Сахар: {'да' if order.sugar else 'нет'}, сливки: {'да' if order.cream else 'нет'}.")
            self.status.set("Стоимость рассчитана. Добавки учитываются для каждой чашки.")
        except ValueError as error:
            self.result.set("Проверьте количество чашек.")
            self.details.set("Введите целое число от 1 до 100.")
            self.status.set(str(error))


# ==================== task03.py ====================

"""Работа 3: интерфейс из трёх методов и полиморфные операции."""

from abc import ABC, abstractmethod
import math
import tkinter as tk
from tkinter import ttk


class BinaryOperation(ABC):
    @abstractmethod
    def name(self) -> str:
        """Название операции для вывода в интерфейсе."""

    @abstractmethod
    def symbol(self) -> str:
        """Знак операции для вывода в интерфейсе."""

    @abstractmethod
    def apply(self, a: float, b: float) -> float:
        """Результат операции над двумя аргументами."""


class Add(BinaryOperation):
    def name(self): return "Сложение"
    def symbol(self): return "+"
    def apply(self, a, b): return a + b


class Subtract(BinaryOperation):
    def name(self): return "Вычитание"
    def symbol(self): return "-"
    def apply(self, a, b): return a - b


class Multiply(BinaryOperation):
    def name(self): return "Умножение"
    def symbol(self): return "*"
    def apply(self, a, b): return a * b


class Divide(BinaryOperation):
    def name(self): return "Деление"
    def symbol(self): return "/"
    def apply(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Деление на ноль запрещено.")
        return a / b


def operations() -> list[BinaryOperation]:
    return [Add(), Subtract(), Multiply(), Divide()]


def parse_number(text: str) -> float:
    value = float(text.strip().replace(",", "."))
    if not math.isfinite(value):
        raise ValueError("Введите конечное число; NaN и Infinity не допускаются.")
    return value


class Task03Page(Page):
    def __init__(self, parent):
        super().__init__(parent, 3, "Интерфейс и полиморфизм", "Абстрактный интерфейс BinaryOperation: name(), symbol(), apply(a, b).")
        self.operations = operations()
        self.a, self.b = tk.StringVar(value="12"), tk.StringVar(value="4")
        controls = row(self.body)
        ttk.Entry(controls, textvariable=self.a, width=12).pack(side="left", padx=(0, 12))
        self.choice = ttk.Combobox(controls, values=[f"{op.name()} ({op.symbol()})" for op in self.operations], state="readonly", width=23)
        self.choice.current(0)
        self.choice.pack(side="left", padx=12)
        ttk.Entry(controls, textvariable=self.b, width=12).pack(side="left", padx=12)
        self.calculate_button = ttk.Button(controls, text="Вычислить", command=self.calculate)
        self.calculate_button.pack(side="left", padx=12)
        self.result = tk.StringVar()
        ttk.Label(self.body, textvariable=self.result, style="Result.TLabel").pack(anchor="w", pady=20)
        self.explanation = tk.Text(self.body, height=12, font=("DejaVu Sans Mono", 13), padx=20, pady=20, wrap="word", borderwidth=0)
        self.explanation.pack(fill="both", expand=True)
        self.calculate()

    def calculate(self):
        try:
            op: BinaryOperation = self.operations[self.choice.current()]
            a, b = parse_number(self.a.get()), parse_number(self.b.get())
            value = op.apply(a, b)
            if not math.isfinite(value):
                raise ArithmeticError("Результат слишком велик.")
            self.result.set(f"{a:g} {op.symbol()} {b:g} = {value:g}")
            self.explanation.configure(state="normal")
            self.explanation.delete("1.0", "end")
            self.explanation.insert("end", f"Название: {op.name()}\nЗнак: {op.symbol()}\nКласс: {type(op).__name__}\n\noperation: BinaryOperation = operations[index]\nresult = operation.apply(a, b)\n\nОдин вызов работает с любой реализацией интерфейса.")
            self.explanation.configure(state="disabled")
            self.status.set("Название, знак и результат получены через один интерфейс.")
        except (ValueError, ArithmeticError) as error:
            self.result.set(f"Ошибка: {error}")


# ==================== task04.py ====================

"""Работа 4: три независимых обработчика событий, без кнопок расчёта."""

import tkinter as tk
from tkinter import ttk


def classify_text(text: str) -> str:
    length = len(text)
    return "Короткая" if length <= 5 else "Нормальная" if length <= 10 else "Длинная"


class Task04Page(Page):
    def __init__(self, parent):
        super().__init__(parent, 4, "Обработка событий", "Три задания: изменение ComboBox, выбор и снятие CheckBox, нажатие клавиши в Entry.")
        box1 = ttk.LabelFrame(self.body, text="1. ComboBox: выбор вида кофе")
        box1.pack(fill="x", pady=(0, 14))
        self.choice = ttk.Combobox(box1, values=list(CoffeeCalculator.PRICES), state="readonly", width=24)
        self.choice.current(0)
        self.choice.pack(side="left", padx=12, pady=10)
        self.coffee_result = tk.StringVar()
        ttk.Label(box1, textvariable=self.coffee_result).pack(side="left", padx=20)
        self.choice.bind("<<ComboboxSelected>>", self.on_coffee)
        box2 = ttk.LabelFrame(self.body, text="2. CheckBox: добавить или убрать сливки")
        box2.pack(fill="x", pady=(0, 14))
        self.cream = tk.BooleanVar(value=False)
        self.checkbox = ttk.Checkbutton(box2, text="Сливки (+30 руб.)", variable=self.cream, command=self.on_cream)
        self.checkbox.pack(side="left", padx=12, pady=10)
        self.cream_result = tk.StringVar()
        ttk.Label(box2, textvariable=self.cream_result).pack(side="left", padx=20)
        box3 = ttk.LabelFrame(self.body, text="3. Entry: классификация строки при нажатии клавиши")
        box3.pack(fill="x", pady=(0, 14))
        self.text = tk.StringVar(value="Python")
        self.entry = ttk.Entry(box3, textvariable=self.text, width=28)
        self.entry.pack(side="left", padx=12, pady=10)
        self.text_result = tk.StringVar()
        ttk.Label(box3, textvariable=self.text_result).pack(side="left", padx=20)
        self.entry.bind("<KeyRelease>", self.on_text)
        ttk.Label(self.body, text="Длина до 5 включительно — короткая; 6-10 — нормальная; больше 10 — длинная.", wraplength=960).pack(anchor="w", pady=15)
        self.on_coffee(); self.on_cream(); self.on_text()
        self.status.set("Измените любой элемент: результат обновится автоматически.")

    def on_coffee(self, event=None):
        coffee = self.choice.get()
        self.coffee_result.set(f"{coffee}: {CoffeeCalculator.PRICES[coffee]:.2f} руб.")
        self.status.set("Обработано изменение ComboBox.")

    def on_cream(self):
        self.cream_result.set(f"Сливки {'выбраны' if self.cream.get() else 'сняты'}; стоимость {120 + (30 if self.cream.get() else 0)} руб.")
        self.status.set("Обработано изменение CheckBox.")

    def on_text(self, event=None):
        self.text_result.set(f"{classify_text(self.text.get())}; символов: {len(self.text.get())}")
        self.status.set("Обработано нажатие клавиши в текстовом поле.")


# ==================== task05.py ====================

"""Работа 5: исключения, в том числе успешное вычисление после ошибки."""

import math
import tkinter as tk
from tkinter import ttk


class ExceptionCalculator:
    def calculate(self, first: str, second: str, operation: BinaryOperation) -> float:
        a, b = parse_number(first), parse_number(second)
        result = operation.apply(a, b)
        if not math.isfinite(result):
            raise OverflowError("Переполнение: результат не является конечным числом.")
        return result


class Task05Page(Page):
    def __init__(self, parent):
        super().__init__(parent, 5, "Обработка исключений", "Калькулятор перехватывает ValueError, ZeroDivisionError и OverflowError.")
        self.calculator = ExceptionCalculator()
        self.operations = operations()
        self.a, self.b = tk.StringVar(value="10"), tk.StringVar(value="2")
        controls = row(self.body)
        ttk.Entry(controls, textvariable=self.a, width=16).pack(side="left", padx=(0, 12))
        self.choice = ttk.Combobox(controls, values=[op.symbol() for op in self.operations], state="readonly", width=6)
        self.choice.current(3)
        self.choice.pack(side="left", padx=12)
        ttk.Entry(controls, textvariable=self.b, width=16).pack(side="left", padx=12)
        self.calculate_button = ttk.Button(controls, text="Вычислить", command=self.calculate)
        self.calculate_button.pack(side="left", padx=12)
        self.log = tk.Text(self.body, height=16, font=("DejaVu Sans Mono", 12), padx=20, pady=16, wrap="word", state="disabled")
        self.log.pack(fill="both", expand=True)
        self.status.set("Проверьте 10 / 0, затем abc + 2, затем 10 / 2.")

    def calculate(self):
        operation = self.operations[self.choice.current()]
        expression = f"{self.a.get()} {operation.symbol()} {self.b.get()}"
        try:
            value = self.calculator.calculate(self.a.get(), self.b.get(), operation)
        except ZeroDivisionError as error:
            message = f"{expression}\nZeroDivisionError: {error}"
            self.status.set("Ошибка деления обработана. Исправьте данные и продолжайте.")
        except ValueError:
            message = f"{expression}\nValueError: введите два корректных конечных числа."
            self.status.set("Ошибка формата обработана. Допустима точка или запятая.")
        except OverflowError as error:
            message = f"{expression}\nOverflowError: {error}"
            self.status.set("Переполнение обработано.")
        else:
            message = f"{expression} = {value:g}"
            self.status.set("Вычисление завершено успешно.")
        finally:
            # finally выполняется и после ошибки, и после успешного вычисления.
            self.log.configure(state="normal")
        self.log.insert("end", message + "\n\n")
        self.log.see("end")
        self.log.configure(state="disabled")


# ==================== task06.py ====================

"""Работа 6: три объекта действительно изменяются в трёх отдельных потоках."""

from dataclasses import dataclass
import threading
import tkinter as tk
from tkinter import ttk


@dataclass(frozen=True)
class MotionSnapshot:
    x: float
    y: float
    steps: int


class MovingObject:
    RADIUS = 22

    def __init__(self, number: int, color: str, x: float, y: float, dx: float, dy: float):
        self.number, self.color = number, color
        self._initial = (x, y, dx, dy)
        self._x, self._y, self._dx, self._dy = self._initial
        self._width, self._height = 1000, 410
        self._steps = 0
        self._paused = True
        self._condition = threading.Condition()
        self._stop = threading.Event()

    def run(self) -> None:
        while not self._stop.is_set():
            with self._condition:
                self._condition.wait_for(lambda: not self._paused or self._stop.is_set())
                if self._stop.is_set():
                    return
                self._x += self._dx
                self._y += self._dy
                r = self.RADIUS
                max_x, max_y = max(r, self._width-r), max(r, self._height-r)
                if self._x < r or self._x > max_x:
                    self._dx = -self._dx
                    self._x = max(r, min(max_x, self._x))
                if self._y < r or self._y > max_y:
                    self._dy = -self._dy
                    self._y = max(r, min(max_y, self._y))
                self._steps += 1
            self._stop.wait(0.016)  # Прерываемое ожидание, без активного цикла.

    def resume(self):
        with self._condition:
            self._paused = False
            self._condition.notify_all()

    def pause(self):
        with self._condition:
            self._paused = True

    def reset(self):
        with self._condition:
            self._paused = True
            self._x, self._y, self._dx, self._dy = self._initial
            self._steps = 0

    def resize(self, width: int, height: int):
        with self._condition:
            self._width, self._height = width, height

    def snapshot(self) -> MotionSnapshot:
        with self._condition:
            return MotionSnapshot(self._x, self._y, self._steps)

    def stop(self):
        self._stop.set()
        with self._condition:
            self._condition.notify_all()


class AnimationEngine:
    def __init__(self):
        self.objects = (
            MovingObject(1, "#287bd1", 100, 100, 2.8, 1.6),
            MovingObject(2, "#e17d38", 370, 210, -2.1, 2.5),
            MovingObject(3, "#28a27f", 650, 140, 2.4, -1.9),
        )
        self.threads = tuple(threading.Thread(target=o.run, name=f"Object-{o.number}", daemon=True) for o in self.objects)
        self._started, self._closed = False, False
        self._lock = threading.Lock()

    def start(self):
        with self._lock:
            if self._closed:
                raise RuntimeError("Движок уже закрыт.")
            if not self._started:
                for thread in self.threads:
                    thread.start()
                self._started = True
            for obj in self.objects:
                obj.resume()

    def pause(self):
        for obj in self.objects:
            obj.pause()

    def reset(self):
        for obj in self.objects:
            obj.reset()

    def close(self):
        with self._lock:
            self._closed = True
            for obj in self.objects:
                obj.stop()
        for thread in self.threads:
            if thread.ident is not None:
                thread.join(timeout=1)


class Task06Page(Page):
    def __init__(self, parent):
        super().__init__(parent, 6, "Три объекта — три потока", "Каждый шар движется в своём threading.Thread. Tkinter только отображает координаты.")
        self.engine = AnimationEngine()
        controls = row(self.body)
        self.start_button = ttk.Button(controls, text="Старт / Продолжить", command=self.start)
        self.start_button.pack(side="left", padx=(0, 12))
        self.pause_button = ttk.Button(controls, text="Пауза", command=self.pause)
        self.pause_button.pack(side="left", padx=12)
        self.reset_button = ttk.Button(controls, text="Сброс", command=self.reset)
        self.reset_button.pack(side="left", padx=12)
        ttk.Label(self.body, text="Object-1: синий     Object-2: оранжевый     Object-3: зелёный").pack(anchor="w", pady=(0, 12))
        self.canvas = tk.Canvas(self.body, width=1000, height=410, background="#ffffff", highlightthickness=1, highlightbackground="#d2deed")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.resize)
        self._items = []
        for obj in self.engine.objects:
            oval = self.canvas.create_oval(0, 0, 0, 0, fill=obj.color, outline="")
            label = self.canvas.create_text(0, 0, text=str(obj.number), fill="white", font=("DejaVu Sans", 12, "bold"))
            self._items.append((oval, label))
        self._after = None
        self.redraw()
        self.status.set("Нажмите Старт, чтобы запустить три рабочих потока.")

    def resize(self, event):
        for obj in self.engine.objects:
            obj.resize(event.width, event.height)

    def start(self):
        self.engine.start()
        self.status.set("Работают Object-1, Object-2, Object-3. Все вызовы Tkinter выполняет главный поток.")

    def pause(self):
        self.engine.pause()
        self.status.set("Пауза. Потоки ожидают продолжения через Condition.")

    def reset(self):
        self.engine.reset()
        self.status.set("Исходные координаты и скорости восстановлены; движение на паузе.")

    def redraw(self):
        for obj, (oval, label) in zip(self.engine.objects, self._items):
            state = obj.snapshot()
            r = obj.RADIUS
            self.canvas.coords(oval, state.x-r, state.y-r, state.x+r, state.y+r)
            self.canvas.coords(label, state.x, state.y)
        self._after = self.after(30, self.redraw)

    def close(self):
        if self._after is not None:
            self.after_cancel(self._after)
            self._after = None
        self.engine.close()


# ==================== task07.py ====================

"""Работа 7: выбор элементов из одного списка в другой, модель и представление."""

from pathlib import Path
import json
import tkinter as tk
from tkinter import ttk


class SelectionModel:
    DEFAULT_ITEMS = ("Python", "Java", "C++", "JavaScript", "C#", "Kotlin", "Go", "Rust", "Swift", "SQL")

    def __init__(self, items=None):
        self.items = tuple(self.DEFAULT_ITEMS if items is None else items)
        if len(set(self.items)) != len(self.items):
            raise ValueError("Исходные элементы должны быть уникальными.")
        self._selected = set()

    @property
    def available(self) -> list[str]:
        return [item for item in self.items if item not in self._selected]

    @property
    def selected(self) -> list[str]:
        return [item for item in self.items if item in self._selected]

    def select(self, items):
        items = set(items)
        if not items.issubset(self.items):
            raise ValueError("Неизвестный элемент списка.")
        self._selected.update(items)

    def deselect(self, items):
        items = set(items)
        if not items.issubset(self.items):
            raise ValueError("Неизвестный элемент списка.")
        self._selected.difference_update(items)

    def reset(self):
        self._selected.clear()

    def save(self, path: Path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"selected": self.selected}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


class Task07Page(Page):
    def __init__(self, parent, export_dir: Path):
        super().__init__(parent, 7, "Два списка", "Выберите языки программирования. Поддерживаются множественный выбор и перенос в обе стороны.")
        self.model = SelectionModel()
        self.export_dir = export_dir
        lists = ttk.Frame(self.body)
        lists.pack(fill="both", expand=True)
        lists.columnconfigure(0, weight=1); lists.columnconfigure(2, weight=1); lists.rowconfigure(1, weight=1)
        self.left_title, self.right_title = tk.StringVar(), tk.StringVar()
        ttk.Label(lists, textvariable=self.left_title).grid(row=0, column=0, sticky="w", pady=(0, 10))
        ttk.Label(lists, textvariable=self.right_title).grid(row=0, column=2, sticky="w", pady=(0, 10))
        self.available = tk.Listbox(lists, selectmode="extended", exportselection=False, font=("DejaVu Sans", 15), activestyle="none", borderwidth=0, highlightthickness=1, highlightbackground="#c9d6e6", selectbackground="#236db5")
        self.selected = tk.Listbox(lists, selectmode="extended", exportselection=False, font=("DejaVu Sans", 15), activestyle="none", borderwidth=0, highlightthickness=1, highlightbackground="#c9d6e6", selectbackground="#236db5")
        self.available.grid(row=1, column=0, sticky="nsew"); self.selected.grid(row=1, column=2, sticky="nsew")
        buttons = ttk.Frame(lists, padding=18)
        buttons.grid(row=1, column=1)
        self.add_button = ttk.Button(buttons, text="Выбранные →", command=self.add)
        self.add_button.pack(fill="x", pady=7)
        self.add_all_button = ttk.Button(buttons, text="Все →", command=self.add_all)
        self.add_all_button.pack(fill="x", pady=7)
        self.remove_button = ttk.Button(buttons, text="← Выбранные", command=self.remove)
        self.remove_button.pack(fill="x", pady=7)
        self.remove_all_button = ttk.Button(buttons, text="← Все", command=self.remove_all)
        self.remove_all_button.pack(fill="x", pady=7)
        controls = row(self.body)
        ttk.Button(controls, text="Сохранить выбор", command=self.save).pack(side="left", padx=(0, 12), pady=(16, 0))
        ttk.Button(controls, text="Сбросить", command=self.remove_all).pack(side="left", padx=12, pady=(16, 0))
        self.available.bind("<Double-Button-1>", lambda event: self.add())
        self.selected.bind("<Double-Button-1>", lambda event: self.remove())
        self.refresh()

    def refresh(self):
        for box, items in [(self.available, self.model.available), (self.selected, self.model.selected)]:
            box.delete(0, "end")
            for item in items:
                box.insert("end", item)
        self.left_title.set(f"Доступно: {len(self.model.available)}")
        self.right_title.set(f"Выбрано: {len(self.model.selected)}")
        self.status.set("Исходный порядок сохраняется; дубликаты невозможны. Ctrl/Shift — множественный выбор.")

    def add(self):
        self.model.select(self.available.get(i) for i in self.available.curselection())
        self.refresh()

    def remove(self):
        self.model.deselect(self.selected.get(i) for i in self.selected.curselection())
        self.refresh()

    def add_all(self):
        self.model.select(self.model.available)
        self.refresh()

    def remove_all(self):
        self.model.reset()
        self.refresh()

    def save(self):
        try:
            self.model.save(self.export_dir / "selection.json")
            self.status.set("Выбранные языки сохранены в exports/selection.json.")
        except OSError as error:
            self.status.set(f"Не удалось записать файл: {error}")


# ==================== task08.py ====================

"""Работа 8: стратегии, наблюдатели и шаблонный метод для матрицы."""

from abc import ABC, abstractmethod
import random
from typing import Callable, final
import tkinter as tk
from tkinter import ttk


class MatrixGenerator(ABC):
    name: str

    @abstractmethod
    def element(self, row: int, col: int, size: int) -> int: ...


class ZeroGenerator(MatrixGenerator):
    name = "Нулевая"
    def element(self, row, col, size): return 0


class IdentityGenerator(MatrixGenerator):
    name = "Единичная"
    def element(self, row, col, size): return int(row == col)


class RandomGenerator(MatrixGenerator):
    name = "Случайная"
    def __init__(self, seed=None): self.random = random.Random(seed)
    def element(self, row, col, size): return self.random.randrange(100)


class DiagonalGenerator(RandomGenerator):
    name = "Диагональная"
    def element(self, row, col, size):
        return super().element(row, col, size) if row == col else 0


class BorderGenerator(RandomGenerator):
    name = "Случайные числа по краям"
    def element(self, row, col, size):
        return super().element(row, col, size) if row in (0, size-1) or col in (0, size-1) else 0


class CheckerboardGenerator(MatrixGenerator):
    """Новый способ: 1 на чётной сумме индексов, 0 на нечётной."""
    name = "Шахматная (новый способ)"
    def element(self, row, col, size): return int((row + col) % 2 == 0)


def generators() -> list[MatrixGenerator]:
    return [ZeroGenerator(), IdentityGenerator(), DiagonalGenerator(), RandomGenerator(), BorderGenerator(), CheckerboardGenerator()]


class MatrixListener(ABC):
    @abstractmethod
    def matrix_changed(self, matrix: "Matrix") -> None: ...


class Matrix:
    def __init__(self, size: int, generator: MatrixGenerator):
        if isinstance(size, bool) or not isinstance(size, int) or not 1 <= size <= 30:
            raise ValueError("Размер матрицы должен быть целым числом от 1 до 30.")
        self.size = size
        self.generator = generator
        self.values = tuple(tuple(0 for _ in range(size)) for _ in range(size))
        self._listeners: list[MatrixListener] = []

    def set_generator(self, generator: MatrixGenerator):
        if not isinstance(generator, MatrixGenerator):
            raise TypeError("Генератор должен реализовывать MatrixGenerator.")
        self.generator = generator

    def add_listener(self, listener: MatrixListener):
        if listener not in self._listeners:
            self._listeners.append(listener)

    def remove_listener(self, listener: MatrixListener):
        self._listeners.remove(listener)

    def update(self):
        # Наблюдатели видят полностью сформированную, неизменяемую матрицу.
        values = tuple(tuple(self.generator.element(r, c, self.size) for c in range(self.size)) for r in range(self.size))
        self.values = values
        for listener in tuple(self._listeners):
            listener.matrix_changed(self)


class TraversalObserver(MatrixListener):
    """Шаблонный метод задаёт порядок шагов; наследники меняют сами шаги."""
    def __init__(self, publish: Callable[[str], None]):
        self.publish = publish

    @final
    def matrix_changed(self, matrix: Matrix):
        self.initialize(matrix.size)
        for row in range(matrix.size):
            for col in range(matrix.size):
                self.accept(row, col, matrix.values[row][col])
        self.publish(self.finish(matrix.size))

    @abstractmethod
    def initialize(self, size: int): ...

    @abstractmethod
    def accept(self, row: int, col: int, value: int): ...

    @abstractmethod
    def finish(self, size: int) -> str: ...


class DisplayObserver(TraversalObserver):
    def initialize(self, size): self.rows = [[] for _ in range(size)]
    def accept(self, row, col, value): self.rows[row].append(f"{value:4d}")
    def finish(self, size): return "\n".join(" ".join(row) for row in self.rows)


class SumObserver(TraversalObserver):
    def initialize(self, size): self.total = 0
    def accept(self, row, col, value): self.total += value
    def finish(self, size): return str(self.total)


class MaxObserver(TraversalObserver):
    def initialize(self, size): self.maximum = None
    def accept(self, row, col, value):
        self.maximum = value if self.maximum is None else max(self.maximum, value)
    def finish(self, size): return str(self.maximum)


class TraceObserver(TraversalObserver):
    def initialize(self, size): self.trace = 0
    def accept(self, row, col, value):
        if row == col: self.trace += value
    def finish(self, size): return str(self.trace)


class MeanObserver(SumObserver):
    """Новая характеристика: среднее арифметическое всех элементов."""
    def finish(self, size): return f"{self.total / (size * size):.4f}"


class Task08Page(Page):
    def __init__(self, parent):
        super().__init__(parent, 8, "Матрицы и паттерны", "Стратегия, наблюдатель, шаблонный метод. Добавлены шахматное заполнение и среднее.")
        self.generators = generators()
        self.matrix = Matrix(10, self.generators[1])
        controls = row(self.body)
        ttk.Label(controls, text="Заполнение:").pack(side="left", padx=(0, 10))
        self.choice = ttk.Combobox(controls, values=[g.name for g in self.generators], state="readonly", width=34)
        self.choice.current(1)
        self.choice.pack(side="left", padx=10)
        self.choice.bind("<<ComboboxSelected>>", lambda event: self.refresh())
        ttk.Button(controls, text="Заполнить заново", command=self.refresh).pack(side="left", padx=15)
        content = ttk.Frame(self.body)
        content.pack(fill="both", expand=True)
        self.text = tk.Text(content, width=52, height=12, font=("DejaVu Sans Mono", 15), padx=15, pady=20, borderwidth=0, wrap="none", state="disabled")
        self.text.pack(side="left", fill="both", expand=True)
        statistics = ttk.Frame(content, padding=(18, 0, 0, 0))
        statistics.pack(side="right", fill="y")
        self.metrics = {}
        statistics.columnconfigure(0, weight=1)
        for index, (title, observer_type) in enumerate([("Максимум", MaxObserver), ("Сумма", SumObserver), ("След", TraceObserver), ("Среднее (новое)", MeanObserver)]):
            statistics.rowconfigure(index, weight=1, uniform="metric")
            card = ttk.LabelFrame(statistics, text=title, padding=6)
            card.grid(row=index, column=0, sticky="nsew", pady=(0, 6))
            variable = tk.StringVar()
            self.metrics[title] = variable
            ttk.Label(card, textvariable=variable, style="Result.TLabel", width=11).pack(anchor="w", padx=4, pady=4)
            self.matrix.add_listener(observer_type(variable.set))
        self.matrix.add_listener(DisplayObserver(self.display))
        self.refresh()

    def display(self, text: str):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("end", text)
        self.text.configure(state="disabled")

    def refresh(self):
        self.matrix.set_generator(self.generators[self.choice.current()])
        self.matrix.update()
        self.status.set("Матрица 10 × 10. Для шахматной: максимум 1, сумма 50, след 10, среднее 0.5000.")


# ==================== app.py ====================

"""Запуск всех восьми работ в одном окне с вкладками."""

from pathlib import Path
import tkinter as tk
from tkinter import ttk


class PracticeApp(tk.Tk):
    def __init__(self, task: int = 1, export_dir: Path | None = None):
        super().__init__()
        self.title("Практикум ООП / Python / Работы 1-8")
        self.geometry("1140x810+20+20")
        self.minsize(1080, 760)
        configure_style(self)
        exports = Path(export_dir) if export_dir is not None else Path(__file__).resolve().parent / "exports"
        ttk.Label(self, text="  ПРАКТИКУМ ООП  /  PYTHON", font=("DejaVu Sans", 12, "bold"), padding=(12, 12)).pack(anchor="w")
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        constructors = [lambda p: Task01Page(p, exports), Task02Page, Task03Page, Task04Page, Task05Page, Task06Page, lambda p: Task07Page(p, exports), Task08Page]
        self.pages = {}
        for number, constructor in enumerate(constructors, 1):
            page = constructor(self.notebook)
            self.pages[number] = page
            self.notebook.add(page, text=f"Работа {number}")
        self.notebook.select(task-1)
        self.protocol("WM_DELETE_WINDOW", self.close)

    def close(self):
        self.pages[6].close()
        self.destroy()


# ==================== demo.py ====================

"""Проверочные примеры для всех восьми моделей, доступные без экрана."""

from pathlib import Path
import time


def run_demo():
    exports = Path(__file__).resolve().parent / "exports"
    students = StudentRepository()
    rows = students.sorted_by("Средний балл", True)
    students.export_csv(exports / "students.csv", rows)
    print(f"1. Студентов: {len(rows)}. Первый по баллу: {rows[0].name} ({rows[0].average_grade}). CSV сохранён.")
    coffee = CoffeeCalculator().total(CoffeeOrder("Капучино", 3, True, True))
    print(f"2. Три капучино с сахаром и сливками: {coffee:.2f} руб.")
    ops = operations()
    print("3. Операции для 12 и 4:", "; ".join(f"{op.name()} = {op.apply(12, 4):g}" for op in ops))
    print("4. Строки:", [(text, classify_text(text)) for text in ["abc", "Python", "Очень длинная строка"]])
    calculator = ExceptionCalculator()
    for a, b, operation in [("10", "0", ops[3]), ("abc", "2", ops[0]), ("10", "2", ops[3])]:
        try:
            print(f"5. {a} {operation.symbol()} {b} = {calculator.calculate(a, b, operation):g}")
        except (ValueError, ArithmeticError) as error:
            print(f"5. Обработано {type(error).__name__}: {error}")
    engine = AnimationEngine()
    try:
        engine.start()
        time.sleep(0.12)
        engine.pause()
        print("6. Шаги трёх потоков:", [(t.name, o.snapshot().steps) for t, o in zip(engine.threads, engine.objects)])
    finally:
        engine.close()
    print("6. Потоки завершены:", all(not t.is_alive() for t in engine.threads))
    selection = SelectionModel()
    selection.select(["Python", "Java", "SQL"])
    selection.save(exports / "selection.json")
    print("7. Выбраны:", selection.selected, "; осталось:", len(selection.available))
    result = {}
    matrix = Matrix(10, CheckerboardGenerator())
    for key, observer in [("max", MaxObserver), ("sum", SumObserver), ("trace", TraceObserver), ("mean", MeanObserver)]:
        matrix.add_listener(observer(lambda value, key=key: result.__setitem__(key, value)))
    matrix.update()
    print("8. Шахматная матрица:", result)


# ==================== ../main.py ====================

#!/usr/bin/env python3
"""python main.py; python main.py --task 7; python main.py --demo."""

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Восемь практических работ по ООП на Python")
    parser.add_argument("--task", type=int, choices=range(1, 9), default=1, help="Номер вкладки при запуске")
    parser.add_argument("--demo", action="store_true", help="Проверочные примеры моделей без графического экрана")
    args = parser.parse_args()
    if args.demo:
        run_demo()
        return 0
    try:
        app = PracticeApp(args.task)
    except ImportError as error:
        print(f"Не удалось загрузить Tkinter: {error}. Проверьте установку модуля tkinter.", file=sys.stderr)
        return 1
    except Exception as error:
        # Ошибку отсутствия экрана поясняем, остальные ошибки не маскируем.
        import tkinter
        if not isinstance(error, tkinter.TclError):
            raise
        print(f"Не удалось открыть окно Tkinter: {error}\nНужен графический рабочий стол. Без экрана доступны --demo и тесты.", file=sys.stderr)
        return 1
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
