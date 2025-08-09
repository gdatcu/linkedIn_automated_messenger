import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import random

# === Variabile globale ===
df = None
driver = None
profil_index = 0
total_profiluri = 0
delay_secunde = 0

# === Notificare popup non-blocantă ===
def notificare_popup(text, durata=1500):
    popup = tk.Toplevel(root)
    popup.title("Notificare")
    popup.geometry("300x80+400+200")
    popup.resizable(False, False)
    tk.Label(popup, text=text, font=("Arial", 12)).pack(expand=True, padx=20, pady=20)
    popup.attributes("-topmost", True)
    popup.update()
    popup.after(durata, popup.destroy)

# === Funcție afișare timer & progressbar ===
def update_timer(secs_ramase, total_secs):
    if secs_ramase >= 0:
        minute = secs_ramase // 60
        secunde = secs_ramase % 60
        status_var.set(f"Următorul mesaj în {minute} min {secunde} sec")
        progress['value'] = ((total_secs - secs_ramase) / total_secs) * 100
        root.after(1000, update_timer, secs_ramase - 1, total_secs)
    else:
        status_var.set("Trimit următorul mesaj...")
        progres_mesaj()

# === Funcția care trimite un singur mesaj ===
def trimite_mesaj_curent():
    global profil_index, total_profiluri

    if profil_index >= total_profiluri:
        status_var.set("Toate mesajele au fost procesate.")
        progress['value'] = 100
        driver.quit()
        messagebox.showinfo("Finalizat", "Toate mesajele au fost trimise!")
        return

    row = df.iloc[profil_index]
    profil_url = row.get('Link LinkedIn', '')
    mesaj = row.get('Mesaj', '')
    nume = row.get('Nume', f'Profilul {profil_index+1}')

    if not profil_url or not mesaj:
        notificare_popup(f"Sar peste {nume} (date lipsă)", durata=2000)
        profil_index += 1
        root.after(500, trimite_mesaj_curent)  # treci imediat la următorul
        return

    try:
        driver.get(profil_url)
        driver.implicitly_wait(5)

        # Deschide conversația
        message_btn = driver.find_element(By.XPATH, "(//button[contains(@aria-label, 'Message')])[2]")
        message_btn.click()
        driver.implicitly_wait(5)

        # Scrie și trimite mesajul
        textarea = driver.find_element(By.XPATH, "//div[contains(@role, 'textbox')]")
        textarea.send_keys(mesaj)
        textarea.send_keys(Keys.RETURN)

        notificare_popup(f"Mesaj trimis către: {nume}", durata=1500)

        # Închide conversația
        try:
            close_xpath = "//span[contains(normalize-space(.), 'Close your conversation with')]/parent::button"
            driver.find_element(By.XPATH, close_xpath).click()
        except Exception:
            pass

    except Exception as e:
        notificare_popup(f"Eroare la {nume}", durata=2000)

    # Decide dacă trebuie pauză sau trece direct
    if profil_index != total_profiluri - 1:
        global delay_secunde
        delay_secunde = random.randint(120, 360)  # între 2 și 6 min
        progress['value'] = 0
        update_timer(delay_secunde, delay_secunde)
    else:
        status_var.set("Toate mesajele au fost procesate.")
        progress['value'] = 100
        driver.quit()
        messagebox.showinfo("Finalizat", "Toate mesajele au fost trimise!")


# === Pornirea procesului după pauză ===
def progres_mesaj():
    global profil_index
    profil_index += 1
    trimite_mesaj_curent()

# === Funcția principală ===
def trimite_mesaje():
    global df, driver, total_profiluri, profil_index

    email = email_entry.get()
    parola = pass_entry.get()
    fisier = file_path.get()

    if not email or not parola or not fisier:
        messagebox.showerror("Eroare", "Completează toate câmpurile și selectează fișierul Excel.")
        return

    try:
        df = pd.read_excel(fisier)
        total_profiluri = len(df)
        profil_index = 0
    except Exception as e:
        messagebox.showerror("Eroare", f"Fișier Excel invalid: {e}")
        return

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    try:
        driver = webdriver.Chrome(options=options)
        driver.get('https://www.linkedin.com/login')
        driver.find_element(By.ID, 'username').send_keys(email)
        driver.find_element(By.ID, 'password').send_keys(parola)
        driver.find_element(By.XPATH, '//button[@type="submit"]').click()
    except Exception as e:
        messagebox.showerror("Eroare", f"Eroare la pornire browser: {e}")
        return

    # Începe cu primul mesaj
    trimite_mesaj_curent()

# === Funcție browsing fișier ===
def browse_file():
    filename = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
    if filename:
        file_path.set(filename)

# === GUI ===
root = tk.Tk()
root.title("LinkedIn Messenger Automată (Async)")

tk.Label(root, text="Email LinkedIn:").grid(row=0, column=0, sticky="e")
email_entry = tk.Entry(root, width=40)
email_entry.grid(row=0, column=1)

tk.Label(root, text="Parolă LinkedIn:").grid(row=1, column=0, sticky="e")
pass_entry = tk.Entry(root, show="*", width=40)
pass_entry.grid(row=1, column=1)

tk.Label(root, text="Fișier Excel:").grid(row=2, column=0, sticky="e")
file_path = tk.StringVar()
tk.Entry(root, textvariable=file_path, width=40).grid(row=2, column=1)
tk.Button(root, text="Caută...", command=browse_file).grid(row=2, column=2)

tk.Button(root, text="Trimite Mesaje", command=trimite_mesaje).grid(row=3, column=1, pady=10)

status_var = tk.StringVar()
tk.Label(root, textvariable=status_var, fg="blue", font=("Arial", 11)).grid(row=4, column=0, columnspan=3, pady=5)

progress = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress.grid(row=5, column=0, columnspan=3, pady=5)

root.mainloop()
