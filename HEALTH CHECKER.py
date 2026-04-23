import tkinter as tk
from tkinter import messagebox

# AI Function
def predict_disease(symptoms):
    symptoms = [s.strip().lower() for s in symptoms.split(",")]

    disease_db = [
        (["fever", "cough", "fatigue"], "Flu",
         "Rest, drink warm fluids, take paracetamol",
         "Stay hydrated, proper sleep"),

        (["fever", "dry cough", "loss of taste"], "COVID-19",
         "Isolate, consult doctor",
         "Wear mask, monitor oxygen"),

        (["headache", "nausea"], "Migraine",
         "Rest in dark room",
         "Avoid stress, proper sleep"),

        (["stomach pain", "vomiting"], "Food Poisoning",
         "Drink ORS, light food",
         "Avoid outside food"),

        (["cold", "sneezing"], "Common Cold",
         "Steam inhalation",
         "Avoid cold drinks"),

        (["burning urination", "pelvic pain"], "UTI",
         "Drink water, consult doctor",
         "Maintain hygiene"),

        (["irregular periods", "cramps"], "Hormonal Imbalance",
         "Consult gynecologist",
         "Healthy lifestyle"),

        (["acne", "oily skin"], "PCOS",
         "Doctor consultation",
         "Balanced diet"),

        (["fever", "rash", "body pain"], "Dengue",
         "Immediate medical care",
         "Avoid mosquitoes"),

        (["fever", "chills"], "Malaria",
         "Medication after test",
         "Use mosquito nets"),
    ]

    best_match = ("Unknown", "Consult doctor", "No precautions")
    max_match = 0

    for symptoms_list, disease, help_text, precaution in disease_db:
        match_count = sum(1 for s in symptoms_list if s in symptoms)

        if match_count > max_match:
            max_match = match_count
            best_match = (disease, help_text, precaution)

    return best_match


# Button Function
def check_health():
    user_input = entry_symptoms.get()

    if not user_input:
        messagebox.showerror("Error", "Enter symptoms!")
        return

    disease, help_text, precaution = predict_disease(user_input)

    result = f"""
🩺 Disease: {disease}

💊 Help:
{help_text}

⚠️ Precautions:
{precaution}
"""
    label_result.config(text=result)


# GUI
root = tk.Tk()
root.title("AI Health Checker")
root.geometry("500x420")
root.config(bg="#dcfce7")  # pastel green

tk.Label(root, text="AI Health Symptom Checker",
         font=("Arial", 16, "bold"),
         bg="#dcfce7", fg="#065f46").pack(pady=10)

tk.Label(root, text="Enter Symptoms:",
         font=("Arial", 12),
         bg="#dcfce7", fg="#065f46").pack()

entry_symptoms = tk.Entry(root, width=40,
                         font=("Arial", 12),
                         bg="#f0fdf4")
entry_symptoms.pack(pady=10)

tk.Button(root, text="Check",
          font=("Arial", 12, "bold"),
          bg="#86efac", fg="#065f46",
          command=check_health).pack(pady=10)

label_result = tk.Label(root, text="",
                        font=("Arial", 12),
                        bg="#dcfce7",
                        fg="#065f46",
                        justify="left", wraplength=420)
label_result.pack(pady=20)

tk.Label(root, text="Stay Healthy 💚",
         bg="#dcfce7", fg="#065f46").pack(side="bottom", pady=10)

root.mainloop()