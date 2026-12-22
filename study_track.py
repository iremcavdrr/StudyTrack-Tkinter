import tkinter as tk

window = tk.Tk()
window.geometry("500x650")
window.title("Study Track")

title_label = tk.Label(window, text="Günlük Çalışmalarım", font=("Arial", 20, "bold"))
title_label.pack()

course_label = tk.Label(window, text="Ders Adı", fg="#1f2937", bg="yellow", font=("Arial", 20, "bold"))
course_label.pack(padx=20, pady=20)
name_entry = tk.Entry(window)
name_entry.pack(pady=5)

duration_label = tk.Label(window, text="Çalışma Süresi", font=("Arial", 20, "bold"), fg="#1f2937", bg="pink")
duration_label.pack()
duration_entry = tk.Entry(window)
duration_entry.pack(pady=5)

category_label = tk.Label(window, text="Çalışma Türü", font=("Arial", 20, "bold"), fg="#1f2937", bg="purple")
category_label.pack()
category_entry = tk.Entry(window)
category_entry.pack(pady=5)

studies = []
VALID_CATEGORIES = ["Konu Anlatımı", "Soru Çözümü", "Tekrar"]

def clear_entries():
    name_entry.delete(0, tk.END)
    duration_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)

def calculate_total():
    total = 0
    for study in studies:
        total += study["duration"]
    return total

def calculate_category_totals():
    category_totals = {"Konu Anlatımı": 0, "Soru Çözümü": 0, "Tekrar": 0}
    for study in studies:
        category = study["category"]
        if category in category_totals:
            category_totals[category] += study["duration"]
    return category_totals

def update_history():
    if not studies:
        return "Henüz çalışma kaydı yok."
    history_text = ""
    for study in studies:
        history_text += f"- {study['course']} | {study['duration']} dk | {study['category']}\n"
    return history_text

def update_interface():
    history_label.config(text=update_history())
    count_label.config(text=f"Çalışma Sayısı: {len(studies)}")
    total_label.config(text=f"Toplam Süre: {calculate_total()} dakika")

    category_totals = calculate_category_totals()
    max_duration = max(category_totals.values()) if category_totals else 0
    if max_duration > 0:
        top_categories = [cat for cat, mins in category_totals.items() if mins == max_duration]
        top_text = f"En fazla çalışılan tür: {', '.join(top_categories)} ({max_duration} dakika)"
    else:
        top_text = "En fazla çalışılan tür: Yok"

    category_totals_label.config(text=f"Konu Anlatımı: {category_totals['Konu Anlatımı']} dakika\nSoru Çözümü: {category_totals['Soru Çözümü']} dakika\nTekrar: {category_totals['Tekrar']} dakika\n{top_text}")

def add_study():
    name = name_entry.get().strip()
    if not name:
        status_label.config(text="Ders adı boş bırakılamaz.", fg="red")
        return

    try:
        duration = int(duration_entry.get().strip())
    except ValueError:
        status_label.config(text="Çalışma süresi geçerli bir tam sayı olmalı.", fg="red")
        return

    if duration <= 0:
        status_label.config(text="Çalışma süresi 0'dan büyük olmalı.", fg="red")
        return

    category = category_entry.get().strip()
    if category not in VALID_CATEGORIES:
        status_label.config(text=f"Geçerli bir tür gir: {', '.join(VALID_CATEGORIES)}", fg="red")
        return

    studies.append({"course": name, "duration": duration, "category": category})
    clear_entries()
    update_interface()
    status_label.config(text="Kayıt başarıyla eklendi.", fg="green")

def clear_studies():
    studies.clear()
    update_interface()
    status_label.config(text="Tüm kayıtlar temizlendi.", fg="blue")

add_button = tk.Button(window, text="Çalışma Ekle", command=add_study)
add_button.pack()

clear_button = tk.Button(window, text="Tüm Kayıtları Temizle", command=clear_studies)
clear_button.pack()

status_label = tk.Label(window, text="")
status_label.pack()

count_label = tk.Label(window, text="Çalışma Sayısı: 0", font=("Arial", 11, "bold"))
count_label.pack()

total_label = tk.Label(window, text="Toplam Süre: 0 dakika", font=("Arial", 11, "bold"))
total_label.pack()

category_totals_label = tk.Label(window, text="Konu Anlatımı: 0 dakika\nSoru Çözümü: 0 dakika\nTekrar: 0 dakika\nEn fazla çalışılan tür: Yok", justify="left", anchor="w", font=("Arial", 11))
category_totals_label.pack()

history_label = tk.Label(window, text="Henüz çalışma kaydı yok.", justify="left", anchor="w", font=("Arial", 11))
history_label.pack()

window.mainloop()