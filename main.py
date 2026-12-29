
import os
import sys
import customtkinter as ctk
def resource_path(filename):
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, filename)

ctk.set_appearance_mode("dark")

BG_COLOR = "#171222"
CARD_COLOR = "#251B35"
PURPLE = "#8054B8"
LIGHT_PURPLE = "#B995E8"
TEXT_COLOR = "#F2EAFB"
MUTED_COLOR = "#B6A7C9"

SPECIALTIES = {
    "Бухгалтер": {
        "price": 380000,
        "duration": {9: 34, 11: 22}
    },
    "Менеджер по государственным закупкам": {
        "price": 380000,
        "duration": {9: 34, 11: 22}
    },
    "Юрист": {
        "price": 380000,
        "duration": {9: 34, 11: 22}
    },
    "Техник-оценщик": {
        "price": 380000,
        "duration": {9: 34, 11: 22}
    },
    "Разработчик программного обеспечения": {
        "price": 420000,
        "duration": {9: 46, 11: 34}
    },
    "Техник по сопровождению и тестированию ПО": {
        "price": 420000,
        "duration": {9: 46, 11: 34}
    },
    "Техник сетевого и системного администрирования": {
        "price": 420000,
        "duration": {9: 46, 11: 34}
    },
    "Техник по информационной безопасности": {
        "price": 420000,
        "duration": {9: 46, 11: 34}
    }
}

app = ctk.CTk()
app.iconbitmap(resource_path("nightshade.ico"))
app.title("ЕКЭБ Калькулятор")
app.geometry("850x700")
app.minsize(400, 350)
app.configure(fg_color=BG_COLOR)

scrollable_frame = ctk.CTkScrollableFrame(
    app,
    fg_color=BG_COLOR,
    scrollbar_button_color=PURPLE,
    scrollbar_button_hover_color=LIGHT_PURPLE
)
scrollable_frame.pack(fill="both", expand=True)

header = ctk.CTkFrame(scrollable_frame, fg_color="transparent")
header.pack(fill="x", padx=35, pady=(35, 25))

title = ctk.CTkLabel(
    header,
    text="ЕКЭБ Калькулятор",
    font=("Arial", 34, "bold"),
    text_color=LIGHT_PURPLE
)
title.pack(anchor="w")

subtitle = ctk.CTkLabel(
    header,
    text="Калькулятор стоимости обучения",
    font=("Arial", 15),
    text_color=MUTED_COLOR
)
subtitle.pack(anchor="w", pady=(5, 0))

card = ctk.CTkFrame(
    scrollable_frame,
    fg_color=CARD_COLOR,
    corner_radius=18
)
card.pack(fill="x", padx=35, pady=(0, 30))

heading = ctk.CTkLabel(
    card,
    text="Расчёт стоимости обучения",
    font=("Arial", 24, "bold"),
    text_color=TEXT_COLOR
)
heading.pack(anchor="w", padx=30, pady=(30, 8))

description = ctk.CTkLabel(
    card,
    text="Выберите специальность и класс поступления.",
    font=("Arial", 13),
    text_color=MUTED_COLOR
)
description.pack(anchor="w", padx=30, pady=(0, 25))

specialty_label = ctk.CTkLabel(
    card,
    text="Образовательная квалификация",
    font=("Arial", 14, "bold"),
    text_color=TEXT_COLOR
)
specialty_label.pack(anchor="w", padx=30)

specialty_menu = ctk.CTkOptionMenu(
    card,
    values=list(SPECIALTIES.keys()),
    height=42,
    fg_color=PURPLE,
    button_color="#684192",
    button_hover_color="#956BC4",
    dropdown_fg_color=CARD_COLOR,
    dropdown_hover_color=PURPLE,
    font=("Arial", 12)
)
specialty_menu.pack(fill="x", padx=30, pady=(8, 25))

grade_label = ctk.CTkLabel(
    card,
    text="Класс поступления",
    font=("Arial", 14, "bold"),
    text_color=TEXT_COLOR
)
grade_label.pack(anchor="w", padx=30)

grade_menu = ctk.CTkOptionMenu(
    card,
    values=["9 класс", "11 класс"],
    height=42,
    fg_color=PURPLE,
    button_color="#684192",
    button_hover_color="#956BC4",
    dropdown_fg_color=CARD_COLOR,
    dropdown_hover_color=PURPLE
)
grade_menu.pack(fill="x", padx=30, pady=(8, 25))

info_frame = ctk.CTkFrame(
    card,
    fg_color="#342747",
    corner_radius=12
)
info_frame.pack(fill="x", padx=30, pady=(0, 20))

duration_info = ctk.CTkLabel(
    info_frame,
    text="Продолжительность обучения: 2 года 10 месяцев",
    font=("Arial", 13),
    text_color=MUTED_COLOR
)
duration_info.pack(pady=15)


def get_duration_text(months):
    years = months // 12
    remaining_months = months % 12

    if years == 0:
        return f"{remaining_months} мес."

    if remaining_months == 0:
        return f"{years} лет"

    return f"{years} лет {remaining_months} мес."


def update_duration(choice=None):
    specialty = specialty_menu.get()
    grade = int(grade_menu.get().split()[0])

    months = SPECIALTIES[specialty]["duration"][grade]

    duration_info.configure(
        text=f"Продолжительность обучения: {get_duration_text(months)}"
    )


specialty_menu.configure(command=update_duration)
grade_menu.configure(command=update_duration)

result_frame = ctk.CTkFrame(
    card,
    fg_color="#342747",
    corner_radius=12
)
result_frame.pack(fill="x", padx=30, pady=(0, 20))

result_label = ctk.CTkLabel(
    result_frame,
    text="Общая стоимость обучения",
    font=("Arial", 14),
    text_color=MUTED_COLOR
)
result_label.pack(pady=(18, 5))

result_value = ctk.CTkLabel(
    result_frame,
    text="0 ₸",
    font=("Arial", 30, "bold"),
    text_color=LIGHT_PURPLE
)
result_value.pack(pady=(0, 18))


def calculate_cost():
    specialty = specialty_menu.get()
    grade = int(grade_menu.get().split()[0])

    data = SPECIALTIES[specialty]
    annual_price = data["price"]
    months = data["duration"][grade]

    total = annual_price * months / 12

    result_value.configure(
        text=f"{total:,.0f} ₸".replace(",", " ")
    )


def reset_calculator():
    specialty_menu.set("Бухгалтер")
    grade_menu.set("9 класс")
    result_value.configure(text="0 ₸")
    update_duration()


calculate_button = ctk.CTkButton(
    card,
    text="Рассчитать стоимость",
    height=45,
    font=("Arial", 15, "bold"),
    fg_color=PURPLE,
    hover_color="#956BC4",
    command=calculate_cost
)
calculate_button.pack(fill="x", padx=30, pady=(0, 10))

reset_button = ctk.CTkButton(
    card,
    text="Сбросить",
    height=38,
    fg_color="#49365D",
    hover_color="#604778",
    command=reset_calculator
)
reset_button.pack(fill="x", padx=30, pady=(0, 15))

source_note = ctk.CTkLabel(
    card,
    text="Данные основаны на опубликованной информации колледжа.",
    font=("Arial", 10),
    text_color=MUTED_COLOR
)
source_note.pack(pady=(0, 15))

update_duration()

app.mainloop()