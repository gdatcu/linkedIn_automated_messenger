============================================
LinkedIn Messenger Automată - README
============================================

Descriere:
Acest program trimite automat mesaje personalizate către profiluri LinkedIn aflate într-un fișier Excel.
Dispune de interfață grafică (Tkinter), notificări non‑blocante după fiecare mesaj trimis, 
cronometru vizual și progressbar care indică timpul rămas până la următorul mesaj.

---

Conținutul pachetului:
- linkedin_tkinter_async.exe           = Executabilul aplicației
- linkedin_tkinter_async.py            = Scriptul Python original
- chromedriver.exe               = Driver Selenium pentru Google Chrome
- cv_list_demo.xlsx               = Fișier Excel demo cu structura corectă
- icon.ico                        = Icon personalizat (opțional)
- README.txt                      = Acest fișier

---

Cerințe:
- Windows 10/11
- Google Chrome instalat
- chromedriver compatibil cu versiunea Chrome (https://sites.google.com/chromium.org/driver/)

---

Setări necesare LinkedIn:
1. **Press Enter to Send** = ON  
   (Settings > Communications > Messaging experience)
2. **Two-step verification** = Off  
   (Settings > Sign in & security)

---

Instrucțiuni de utilizare:
1. Pune toate fișierele în același folder.
2. Rulează `linkedin_tkinter.exe` sau scriptul Python.
3. Introdu email și parolă LinkedIn.
4. Selectează un fișier Excel cu:
   - Nume
   - Link LinkedIn
   - Mesaj
5. Apasă „Trimite Mesaje”.

---

Cum funcționează:
- Trimite mesaj la fiecare profil din listă.
- Notificare popup non‑blocantă după fiecare mesaj.
- Între mesaje (cu excepția ultimului):
  - Cronometru vizual + progressbar care se umple treptat.
  - Pauză aleatorie 2–6 minute pentru a evita restricții LinkedIn.
- La final apare mesaj de finalizare.

---

Notă importantă despre varianta .EXE:
- Progress bar-ul și notificările apar corect în varianta Python.
- Dacă modifici scriptul, trebuie să RECOMPILI `.exe` folosind ultima versiune de cod:
    1. Șterge folderele `build` și `dist` anterioare.
    2. În Command Prompt:
       ```
       python -m PyInstaller --onefile --windowed --icon=icon.ico linkedin_tkinter.py
       ```
    3. Mută `chromedriver.exe` și fișierele necesare lângă noul `.exe`.
    4. Rulează noul `.exe`.
- Dacă folosești un `.exe` vechi, modificările (timer, progressbar, notificări) NU vor apărea.

---

Bune practici:
- Nu trimite >10–15 mesaje/oră.
- Personalizează mesajele pentru a nu fi detectate ca spam.
- Nu distribui datele de autentificare.

---

Depanare:
- Verifică compatibilitatea Chrome/chromedriver.
- Confirmă setările LinkedIn (Press Enter to Send ON; Two-step OFF).
- Toate fișierele să fie în același folder.
- Pentru rulare direct din Python:
    ```
    pip install selenium pandas openpyxl
    python linkedin_tkinter.py
    ```

---

Credits:
Creat și optimizat de **QualiAdept**  
Contact: 📧 george@qualiadept.eu

============================================
