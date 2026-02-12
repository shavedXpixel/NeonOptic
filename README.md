# NeonOptic 🟢

> A futuristic, cyberpunk-themed system monitor for the terminal.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Style](https://img.shields.io/badge/Style-Cyberpunk-neon)

**NeonOptic** is a lightweight, terminal-based dashboard that visualizes your system resources (CPU, RAM, Network, Processes) with a "Matrix" digital rain aesthetic. Built purely in Python using `Textual` and `psutil`.

---

## ⚡ Features

* **Real-time Monitoring:** Live updates for CPU load, Memory usage, and Network traffic.
* **Visual Analytics:** Dynamic progress bars that change color (Green → Yellow → Red) based on load.
* **Process Manager:** Auto-sorting table of top 10 CPU-consuming processes.
* **Matrix Mode:** Toggleable digital rain background animation (Press `M`).
* **Cross-Platform:** Runs on Windows, macOS, and Linux.

## 🛠 Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/shavedXpixel/NeonOptic.git](https://github.com/shavedXpixel/NeonOptic.git)
    cd NeonOptic
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    
    # Windows
    .\venv\Scripts\activate
    
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

Run the application module:
```bash
python -m app.main
```

Gemini said
I see the issue in your second screenshot (image_69b9d9.png). This is a very common "gotcha" with Python projects!

The Fix: Activate Your Virtual Environment
In your second screenshot (the black Command Prompt window), you are getting ModuleNotFoundError: No module named 'textual'.

Reason: You installed the libraries inside a virtual environment (venv), but that specific Command Prompt window doesn't know about it yet. You can see your VS Code terminal (first screenshot) has (venv) in green on the right side—that's why it works there.

Solution:
Run this command in your Command Prompt before running the app:

PowerShell
.\venv\Scripts\activate
You should see (venv) appear at the start of your command line. Then run:

PowerShell
python -m app.main
Now that you have the Matrix Rain (Phase 4) and the Live Stats (Phase 3) integrated, let's finish this with the final polish so it looks professional on GitHub.

Phase 5: Final Polish & Professional README
A GitHub project without a good README is like a Ferrari without paint. We need to make it look professional immediately.

1. Updated Folder Structure
We will add an assets folder for screenshots and finalize the root files.

Plaintext
NeonOptic/
│
├── app/
│   ├── ... (all your python files)
│
├── assets/              # NEW FOLDER (For README images)
│   └── demo.gif         # (You will add this later)
│
├── .gitignore           # (Already created)
├── requirements.txt     # (We will freeze versions)
└── README.md            # UPDATED (The "Face" of the project)
2. Create assets folder
Run this in your terminal:

Bash
mkdir assets
(Later, you will take a screenshot or record a GIF of your running app and save it here as demo.gif).

3. Freeze Dependencies
Let's ensure anyone who downloads this gets the exact right versions.

Bash
pip freeze > requirements.txt
4. The Professional README
Replace the contents of README.md with this professional documentation.

Markdown
# NeonOptic 🟢

> A futuristic, cyberpunk-themed system monitor for the terminal.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Style](https://img.shields.io/badge/Style-Cyberpunk-neon)

**NeonOptic** is a lightweight, terminal-based dashboard that visualizes your system resources (CPU, RAM, Network, Processes) with a "Matrix" digital rain aesthetic. Built purely in Python using `Textual` and `psutil`.

---

## ⚡ Features

* **Real-time Monitoring:** Live updates for CPU load, Memory usage, and Network traffic.
* **Visual Analytics:** Dynamic progress bars that change color (Green → Yellow → Red) based on load.
* **Process Manager:** Auto-sorting table of top 10 CPU-consuming processes.
* **Matrix Mode:** Toggleable digital rain background animation (Press `M`).
* **Cross-Platform:** Runs on Windows, macOS, and Linux.

## 🛠 Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/shavedXpixel/NeonOptic.git](https://github.com/shavedXpixel/NeonOptic.git)
    cd NeonOptic
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    
    # Windows
    .\venv\Scripts\activate
    
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

Run the application module:
```bash
python -m app.main
```

## Keyboard Controls

### Key     	Action
    M   	    Toggle "Matrix Rain" Background
    Q       	Quit Application

## 🏗 Tech Stack
Core: Python 3.11+

UI Framework: Textual (TUI)

System Stats: psutil

Rendering: Rich

## 🤝 Contributing
Fork the Project

Create your Feature Branch (git checkout -b feature/AmazingFeature)

Commit your Changes (git commit -m 'Add some AmazingFeature')

Push to the Branch (git push origin feature/AmazingFeature)

Open a Pull Request

#### 5. Final Execution & Verify
1.  Run the app one last time (`python -m app.main`).
2.  **Take a Screenshot:** maximize the window, wait for the rain, and take a screenshot.
3.  **Take a GIF (Optional):** Use a tool like **ScreenToGif** (Windows) or **Peek** (Linux) to record 5 seconds of the app running. Save it as `assets/demo.gif` to make your README pop.

#### 6. Final Git Commit (The Big Push)
Now we push everything to GitHub.

```bash
# 1. Add all new files
git add .

# 2. Commit
git commit -m "chore: Finalize project with documentation and polish"

# 3. Rename branch to main (standard practice)
git branch -m main

# 4. Link to your GitHub Repo (REPLACE WITH YOUR ACTUAL URL)
# Go to GitHub.com -> New Repo -> Name it "NeonOptic" -> Copy the URL
git remote add origin https://github.com/shavedXpixel/NeonOptic.git

# 5. Push
git push -u origin main
