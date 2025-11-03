# 🎀 Cute Password Manager

<div align="center">
  <img src="image.png" alt="Cute Password Manager" width="200" />
</div>

A modern, secure password manager built with Python and PyQt6. Features AES-128 encryption, a sleek user interface, and a standalone Windows executable.

## ✨ Key Features

- **🔐 AES-128 Encryption** - Military-grade Fernet encryption for all passwords
- **💾 Encrypted SQLite Database** - Persistent local storage with no internet required
- **� Modern PyQt6 UI** - Beautiful, responsive interface with pastel pink theme
- **🔍 Search & Filter** - Quickly find passwords by site name
- **🎲 Password Generator** - Create strong, random passwords
- **📋 Copy to Clipboard** - One-click password copying
- **✏️ Full CRUD Operations** - Add, view, edit, delete passwords
- **📦 Standalone .exe** - No Python installation needed

## 🚀 Quick Start

### Option 1: Run Executable (Windows)
Simply download and run `dist/CutePasswordManager.exe` - no installation needed!

### Option 2: Run from Source
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python password_manager.py
```

## 🏗️ Project Structure

```
├── password_manager.py          # Main GUI (PyQt6) - 746 lines
├── crypto_utils.py              # Encryption & database layer
├── password_generator.py        # Password generation utility
├── build_exe.py                 # PyInstaller build script
├── requirements.txt             # Python dependencies
├── hkbaby.png & hk.png         # Custom UI images
├── dist/
│   └── CutePasswordManager.exe  # Compiled Windows executable
└── README.md
```

## 🔒 Security Architecture

### Encryption Flow
```
User Password → Fernet Cipher → Binary Blob → SQLite DB
SQLite DB → Fernet Decipher → Original Password
```

- **Algorithm**: AES-128 (via cryptography library's Fernet)
- **Key Storage**: Local `encryption.key` file
- **Database**: SQLite with encrypted password field
- **No Cloud**: Everything stays on your machine

### Key Files
- `encryption.key` - Master encryption key (keep safe!)
- `passwords.db` - SQLite database with encrypted passwords
- Full source code available for security audit

## 💻 Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **GUI Framework** | PyQt6 | 6.10.0+ |
| **Encryption** | cryptography (Fernet) | 41.0.7+ |
| **Database** | SQLite3 | Built-in |
| **Image Processing** | Pillow (PIL) | 10.1.0+ |
| **Executable Builder** | PyInstaller | 6.16.0+ |
| **Language** | Python | 3.11+ |

## 📊 Code Metrics

- **password_manager.py**: 746 lines (Main GUI with PyQt6)
- **crypto_utils.py**: 150+ lines (Encryption & database)
- **password_generator.py**: Strong password generation utility
- **Total**: ~1000 lines of clean, commented Python code

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Modern GUI development with PyQt6
- ✅ Cryptographic security with Fernet/AES
- ✅ Database design and SQL queries
- ✅ Desktop application packaging (PyInstaller)
- ✅ Professional UI/UX design principles
- ✅ Code organization and best practices

## 📦 Build Your Own .exe

```bash
python build_exe.py
```

This creates a standalone Windows executable with:
- Custom icon (hkbaby.png embedded)
- All dependencies bundled
- No Python installation required

## ⚙️ Requirements

```
PyQt6==6.10.0
cryptography==41.0.7
Pillow==10.1.0
PyInstaller==6.16.0
```

## ⚠️ Important Notes

- **Backup your key**: `encryption.key` is essential - losing it means losing access to all passwords
- **Local only**: No cloud sync, no internet required, everything stays on your machine
- **Single user**: This is a local desktop app, not for multi-user scenarios
- **Windows focused**: Built and tested on Windows 11, .exe provided

## 📄 License

Open source for personal and portfolio use.

## 🤝 Future Enhancements

Potential features:
- [ ] Password strength meter
- [ ] Master password authentication
- [ ] Export/Import functionality
- [ ] Dark mode toggle
- [ ] Keyboard shortcuts
- [ ] Password expiration alerts
- Back up your password database regularly
- Consider the physical security of your laptop
- Use a strong laptop password to prevent unauthorized access

Enjoy your cute password manager! 🎀💕

---

Made with 💖 and pastel pink! 🌸
