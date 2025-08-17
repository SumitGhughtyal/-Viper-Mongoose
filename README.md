# Python Keylogger & Detection Tool

## 📜 Description

This project demonstrates a fundamental concept in cybersecurity by showcasing both offensive and defensive techniques. It includes a simple keylogger built with Python to capture keystrokes and a corresponding detection script that scans for such suspicious processes.

This project was built for educational purposes to understand malware basics and defense strategies.

## 🔥 Key Features

- **Keylogger (`keylogger.py`):**
  - Logs keystrokes to a `log.txt` file.
  - Handles special characters (e.g., Space, Enter, Shift).
  - Can be stopped by pressing the `Esc` key.
- **Detector (`detector.py`):**
  - Scans all running processes.
  - Uses signature-based detection to identify the keylogger by its script name.
  - Triggers a system pop-up alert if a suspicious process is found.

## 🛠️ Tech Stack

- **Language:** Python
- **Libraries:**
  - `pynput`: For monitoring keyboard events.
  - `psutil`: For scanning system processes.
  - `tkinter`: For the pop-up alert system.

## ⚠️ Ethical Warning

This tool is for educational purposes only. Using a keylogger on any system without explicit, authorized permission is illegal and unethical. The author is not responsible for any misuse of this code.

## 🚀 Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://your-repo-link-here.git](https://your-repo-link-here.git)
    cd keylogger_project
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Create the environment
    python -m venv venv

    # Activate on Windows
    .\venv\Scripts\activate

    # Activate on macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

You will need two separate terminals to run the keylogger and the detector simultaneously.

1.  **Start the keylogger (Terminal 1):**
    ```bash
    python src/keylogger.py
    ```

2.  **Run the detector (Terminal 2):**
    ```bash
    python src/detector.py
    ```

The detector will immediately scan and find the running keylogger, triggering an alert. Keystrokes from Terminal 1 will be logged to `log.txt` until you press `Esc`.