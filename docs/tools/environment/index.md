---
title: "Environment"
date: 2026-08-01
---
We will set up your Windows computer with four main tools: **WSL** (Linux), **VS Code**, the **WSL Extension**, and **Zsh**.

---

## 1. Install WSL (Windows Subsystem for Linux)

WSL lets you run Linux directly inside Windows.

1. Open **PowerShell** as Administrator (right-click -> *Run as administrator*).
2. Type this command and press **Enter**:

```powershell
wsl --install
```

3. Restart your computer.
4. When it reboots, an Ubuntu window will open automatically. Pick a **username** and **password** when prompted.

---

## 2. Install VS Code

VS Code is the editor where you will write your code.

1. Download the installer from [code.visualstudio.com](https://code.visualstudio.com/).
2. Run the installer using the default options.

---

## 3. Install the VS Code WSL Extension

This allows VS Code to edit files inside your Linux terminal.

1. Open **VS Code**.
2. Open the Extensions tab (`Ctrl` + `Shift` + `X`).
3. Search for **WSL** (by Microsoft) and click **Install**.

---

## 4. Install Zsh in WSL

Zsh is a shell that makes working in the terminal cleaner and easier.

1. Open your **Ubuntu / WSL terminal**.
2. Update Linux:
```bash
sudo apt update && sudo apt upgrade -y
```


3. Install Zsh:
```bash
sudo apt install zsh -y
```


4. Set Zsh as your default shell:
```bash
chsh -s $(which zsh)
```


5. Install **Oh My Zsh** for useful shortcuts and themes:
```bash
sh -c "$(curl -fsSL [https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh](https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh))"

```


6. Download and enable the **Honukai** theme:

* **Download the theme file** into the Oh My Zsh custom themes folder:
```bash
curl -o ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/themes/honukai.zsh-theme https://raw.githubusercontent.com/oskarzowie/honukai-iterm/master/honukai.zsh-theme

```


* **Set Honukai as your active theme** in `~/.zshrc`:
```bash
sed -i 's/ZSH_THEME=".*"/ZSH_THEME="honukai"/' ~/.zshrc

```


7. Close and reopen your terminal window.


That's it—everything is ready to go.

