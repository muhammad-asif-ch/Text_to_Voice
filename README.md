# 🗣️ Text-to-Speech (TTS) in Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?logo=windows)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen)

> 🎧 A simple and lightweight **Text-to-Speech (TTS)** application built in **Python** using the **Windows Speech API (SAPI)**.  
> Enter any text, and your computer will speak it aloud instantly.

---

## 🚀 Features

- 🎤 Converts typed text into real-time speech  
- 🔁 Runs continuously until you type `exit`  
- 💬 Supports both single words and full sentences  
- ⚙️ Works completely offline using Windows’ built-in voice engine  
- 🧩 Lightweight, clean, and beginner-friendly Python code  

---

## 🧠 How It Works

This script uses the **`win32com.client`** module to access **Microsoft Speech API (SAPI)** — the same engine used by Windows Narrator.  
Each time you type a message, it is sent to the SAPI engine, which vocalizes it using the system’s default voice.

---

## 🧰 Requirements

- 🐍 Python 3.x  
- 💻 Windows OS  
- 📦 Python library: `pywin32`

Install the dependency:
```bash
pip install pywin32
````

---

## 💻 Usage

1. Clone this repository:

   ```bash
   git clone https://github.com/yourusername/Text-To-Speech.git
   cd Text-To-Speech
   ```

2. Run the Python script:

   ```bash
   python tts.py
   ```

3. Type any word or sentence, and your computer will speak it aloud.

4. To quit:

   ```
   exit
   ```

---

## 🧾 Example

```
Enter the word or sentence you want the computer to speak (or 'exit' to quit): Hello, world!
🔊 (Computer speaks: “Hello, world!”)
```

---

## 🧑‍💻 Code Overview

```python
import win32com.client

speaker = win32com.client.Dispatch("SAPI.SpVoice")

while True:
    s = input("Enter the word or sentence you want the computer to speak (or 'exit' to quit): ")
    
    if s.lower() == 'exit':
        break

    speaker.Speak(s)
```

---

## 🛠️ Future Improvements

* Add GUI (using **Tkinter** or **PyQt5**)
* Add voice selection (male/female, different accents)
* Add speed and volume control
* Support reading text files or exporting speech as `.mp3` or `.wav`

---

## 🧑‍🎨 Preview Banner

![TTS Banner](https://raw.githubusercontent.com/yourusername/Text-To-Speech/main/assets/banner.png)

*(You can replace this image link with your own banner hosted in your repo, e.g. `/assets/banner.png`)*

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use and modify it for personal or educational projects.

---

## 👨‍💻 Author

**Muhammad Asif**
🎓 BS Computer Science | 💡 Passionate about Python, AI & Automation
📫 [GitHub](https://github.com/muhammad-asif-ch) · [LinkedIn](https://www.linkedin.com/in/%20muhammad-asif-ds) · [Portfolio](#)

---

⭐ **If you like this project, consider giving it a star on GitHub!**

