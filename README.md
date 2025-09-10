# Week 7 Activity - ASCII Code

This project was developed as part of the **Computer Architecture course** at the **University of Cundinamarca**.

The program implements a **simple ASCII-based encryption system** with a graphical interface using **Python and Flet**.

---

## 📖 General description
The goal of this project is to allow the user to enter a message through a graphical interface, encrypt it by adding **+1 to the ASCII code** of each character, and save the result into a text file called **`arqcomp.txt`**.  
Additionally, the program displays on screen the ASCII codes of each character, distinguishing between **printable characters** and **control characters**.

---

## 🚀 Main features
- Input text via a graphical text field.
- Display of the original message.
- Automatic encryption (ASCII + 1) with display of the encrypted message.
- Display of a table with:
  - Original character.
  - ASCII code in decimal.
  - Description (if control).
- Automatic saving of the encrypted message in `arqcomp.txt`.
- Correct recognition of:
  - Uppercase and lowercase letters.
  - Numbers.
  - Symbols.
  - Spaces and special characters.

---

## 📂 Project structure
```
ascii-app/
│-- main.py          # Python source code
│-- main.exe         # Executable (generated with Flet Pack or PyInstaller)
│-- arqcomp.txt      # Output file with encrypted message
│-- README_ES.md     # Documentation in Spanish
│-- README_EN.md     # Documentation in English
```

---

## 🛠 Requirements
- Python 3.8 or higher.
- Required libraries:
  - [Flet](https://flet.dev/) → `pip install flet`
  - PyInstaller (optional, for executable generation) → `pip install pyinstaller`

---

## ⚙️ Installation and execution

### 1. Clone or download the project
```bash
git clone https://github.com/bitsbyseb/ascii-app.git
cd ascii-app 
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```
(If `requirements.txt` is not available, install manually: `pip install flet`).

### 3. Run in development mode
```bash
python main.py
```

### 4. Generate executable (optional)
With PyInstaller:
```bash
pyinstaller --onefile --noconsole main.py
```
With Flet Pack:
```bash
flet pack main.py
```

The executable will be located in the `dist/` folder.

---

## 📋 How to use
1. Run the program (`main.exe` or `python main.py`).
2. Write a message in the text field.
3. Click the **Encrypt and Save** button.
4. View the encrypted message on screen and in the `arqcomp.txt` file.

---

## 👤 Author
- **Name:** Johan Puentes  
- **ID:** [your ID here]  

