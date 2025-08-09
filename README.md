# LinkedIn Automated Messenger

This program automatically sends personalized messages to LinkedIn profiles listed in an Excel file.

The application features a graphical user interface (**Tkinter**), **non-blocking notifications** after each message, a real-time **countdown timer**, and a **progress bar** that shows the time remaining until the next message is sent.

---

## Package Contents

- `linkedin_tkinter.exe`   — Compiled Windows executable (from the Python script)
- `linkedin_tkinter.py`   — Original Python script (for customization or troubleshooting)
- `chromedriver.exe`     — Required Selenium driver for Google Chrome
- `cv_list_demo.xlsx`    — Sample Excel file (correct column structure)
- `icon.ico`           — Custom icon (optional)
- `README.md`          — This instruction file

---

## Requirements

- Windows 10/11
- Google Chrome (installed)
- `chromedriver.exe` matching your Chrome version  
  [Get it here](https://sites.google.com/chromium.org/driver/)

---

## Required LinkedIn Settings

**Before using this app, make sure to:**

1. **Enable “Press Enter to Send”**  
   (*Settings > Communications > Messaging experience > Press Enter to Send = ON*)  
   Allows the script to send messages by pressing Enter.

2. **Disable Two-step verification**  
   (*Settings > Sign in & security > Two-step verification = Off*)  
   Prevents login being blocked by verification codes.

---

## Usage Instructions

1. Place all files in the same folder (e.g., `LinkedInMessenger`).
2. Run the application:
   - Double-click `linkedin_tkinter.exe`  
     *or*
   - Run the Python script:
     ```
     python linkedin_tkinter.py
     ```
3. In the application window:
   - Enter your LinkedIn email and password.
   - Click **Browse...** to select your Excel file with contacts and messages.
   - Ensure your Excel file has these columns:
     - `Name`
     - `LinkedIn Link` (full LinkedIn profile URL)
     - `Message` (personalized text)
4. Click **Send Messages** to start.

---

## How It Works

- The app processes each profile in your Excel list.
- Sends the specified message and displays a non-blocking popup notification.
- After each message (except the last), a countdown timer and progress bar show the time until the next message is sent.
- Pauses between messages are random (2–6 min) to minimize LinkedIn restrictions.
- Upon completion, you’ll see a “done” notification and the status will indicate all messages have been processed.

---

## Important – About the `.exe` Version

- Timer and notifications work when running the Python script directly.
- If you make changes to the script, **you must recompile** the `.exe` with the latest code:
    1. Delete old `build` and `dist` folders.
    2. In command prompt, run:
        ```
        python -m PyInstaller --onefile --windowed --icon=icon.ico linkedin_tkinter.py
        ```
    3. Place the new `.exe`, `chromedriver.exe`, and other files in the same folder.
- If you use an old `.exe`, notifications and the progress bar might not appear.

---

## Best Practices

- Do not send more than 10–15 messages per hour to avoid LinkedIn restrictions.
- Always personalize your messages (avoid spam).
- Never share your LinkedIn login credentials.
- Keep `chromedriver.exe` in the same folder as the `.exe` or script.

---

## Troubleshooting

- Make sure your Chrome and `chromedriver.exe` versions match.
- Double-check LinkedIn settings (**Press Enter to Send: ON**; **Two-step verification: OFF**).
- Ensure all required files are together in one folder.
- To run with Python, set up dependencies:
    ```
    pip install selenium pandas openpyxl
    python linkedin_tkinter.py
    ```

---

## Credits

Created and optimized by **QualiAdept**

Contact: [george@qualiadept.eu](mailto:george@qualiadept.eu)

---

Thank you for using LinkedIn Automated Messenger!
