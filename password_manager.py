import sys
import json
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QDialog, QLabel, QTextEdit, 
                             QMessageBox, QHeaderView, QSplitter, QListWidget,
                             QListWidgetItem, QFrame)
from PyQt6.QtCore import Qt, QSize, QTimer
from PyQt6.QtGui import QFont, QColor, QIcon, QPixmap
from crypto_utils import PasswordEncryption, PasswordDatabase


class ModernPasswordManager(QMainWindow):
    """Modern password manager with PyQt6 - sleek and beautiful."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🎀 Cute Password Manager 💖")
        self.setGeometry(100, 100, 1200, 700)
        
        # Initialize encryption and database
        self.encryption = PasswordEncryption()
        self.db = PasswordDatabase(encryption=self.encryption)
        self.current_password_id = None
        
        self._setup_styles()
        self._create_ui()
        self._load_passwords()
    
    def _setup_styles(self):
        """Setup modern CSS styling."""
        style = """
        QMainWindow {
            background-color: #f5f5f5;
        }
        
        QWidget {
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        /* Pink gradient header */
        QLabel#header {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                       stop:0 #FF69B4, stop:1 #FFB6D9);
            color: white;
            padding: 20px;
            font-weight: bold;
            font-size: 24px;
            border-radius: 0px;
        }
        
        QLabel {
            color: #2c2c2c;
        }
        
        /* Buttons */
        QPushButton {
            background-color: #FFB6D9;
            color: #2c2c2c;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            font-weight: bold;
            font-size: 11px;
        }
        
        QPushButton:hover {
            background-color: #FF69B4;
            color: white;
        }
        
        QPushButton:pressed {
            background-color: #FF1493;
            color: white;
        }
        
        /* Add button special style */
        QPushButton#addBtn {
            background-color: #FF69B4;
            color: white;
            padding: 12px 25px;
            font-size: 12px;
            font-weight: bold;
        }
        
        QPushButton#addBtn:hover {
            background-color: #FF1493;
            color: white;
        }
        
        /* Input fields */
        QLineEdit {
            border: 2px solid #FFB6D9;
            border-radius: 5px;
            padding: 8px;
            font-size: 11px;
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        QLineEdit:focus {
            border: 2px solid #FF69B4;
            background-color: #FFF0F5;
            color: #2c2c2c;
        }
        
        QTextEdit {
            border: 2px solid #FFB6D9;
            border-radius: 5px;
            padding: 8px;
            font-size: 11px;
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        QTextEdit:focus {
            border: 2px solid #FF69B4;
            background-color: #FFF0F5;
            color: #2c2c2c;
        }
        
        /* Table styling */
        QTableWidget {
            border: none;
            gridline-color: #FFD1E8;
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        QTableWidget::item {
            padding: 8px;
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        QTableWidget::item:selected {
            background-color: #FFB6D9;
            color: #2c2c2c;
        }
        
        QHeaderView::section {
            background-color: #FF69B4;
            color: white;
            padding: 5px;
            border: none;
            font-weight: bold;
        }
        
        /* List widget */
        QListWidget {
            border: 2px solid #FFD1E8;
            border-radius: 5px;
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        QListWidget::item {
            padding: 10px;
            border-bottom: 1px solid #FFE0F0;
            color: #2c2c2c;
        }
        
        QListWidget::item:selected {
            background-color: #FFB6D9;
            color: #2c2c2c;
            font-weight: bold;
        }
        
        /* Frame styling */
        QFrame {
            border: 2px solid #FFD1E8;
            border-radius: 8px;
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        /* Dialog styling */
        QDialog {
            background-color: #ffffff;
            color: #2c2c2c;
        }
        
        /* Scrollbar */
        QScrollBar:vertical {
            background-color: #f5f5f5;
            width: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:vertical {
            background-color: #FFB6D9;
            border-radius: 6px;
        }
        
        QScrollBar::handle:vertical:hover {
            background-color: #FF69B4;
        }
        """
        self.setStyleSheet(style)
    
    def _create_ui(self):
        """Create the main UI."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Header
        header = self._create_header()
        layout.addWidget(header)
        
        # Main content area with splitter
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)
        
        # Left sidebar - password list
        left_panel = self._create_left_panel()
        main_layout.addWidget(left_panel, 2)
        
        # Right panel - details and actions
        right_panel = self._create_right_panel()
        main_layout.addWidget(right_panel, 3)
        
        content_widget = QWidget()
        content_widget.setLayout(main_layout)
        layout.addWidget(content_widget)
        
        central_widget.setLayout(layout)
    
    def _create_header(self):
        """Create the pink header with image."""
        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #FF69B4, stop:1 #FFB6D9);
                border: none;
                border-radius: 0px;
            }
        """)
        header.setFixedHeight(140)
        
        layout = QHBoxLayout()
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(15)
        
        # Add hkbaby.png on left
        try:
            import os
            img_path = os.path.join(os.path.dirname(__file__), "hkbaby.png")
            if os.path.exists(img_path):
                img_label = QLabel()
                pixmap = QPixmap(img_path)
                scaled_pixmap = pixmap.scaledToHeight(120, Qt.TransformationMode.SmoothTransformation)
                img_label.setPixmap(scaled_pixmap)
                img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                layout.addWidget(img_label, 0)
        except:
            pass
        
        # Title in center
        title_layout = QVBoxLayout()
        title_layout.setSpacing(10)
        
        title = QLabel("Cute Password Manager")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setStyleSheet("color: white;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_layout.addWidget(title)
        
        subtitle = QLabel("Your passwords are safe and sound ✨")
        subtitle.setFont(QFont("Arial", 10))
        subtitle.setStyleSheet("color: rgba(255, 255, 255, 200);")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_layout.addWidget(subtitle)
        
        layout.addLayout(title_layout, 1)
        
        # Add hk.png on right
        try:
            import os
            img_path = os.path.join(os.path.dirname(__file__), "hk.png")
            if os.path.exists(img_path):
                img_label2 = QLabel()
                pixmap2 = QPixmap(img_path)
                scaled_pixmap2 = pixmap2.scaledToHeight(120, Qt.TransformationMode.SmoothTransformation)
                img_label2.setPixmap(scaled_pixmap2)
                img_label2.setAlignment(Qt.AlignmentFlag.AlignCenter)
                layout.addWidget(img_label2, 0)
        except:
            pass
        
        header.setLayout(layout)
        return header
    
    def _create_left_panel(self):
        """Create left sidebar with password list."""
        panel = QFrame()
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        
        title = QLabel("🔒 Your Passwords")
        title.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        title.setStyleSheet("color: #FF69B4;")
        layout.addWidget(title)
        
        # Search box
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("🔍 Search passwords...")
        self.search_box.textChanged.connect(self._on_search)
        layout.addWidget(self.search_box)
        
        # Password list
        self.password_list = QListWidget()
        self.password_list.itemSelectionChanged.connect(self._on_password_select)
        layout.addWidget(self.password_list)
        
        # Add button
        add_btn = QPushButton("💖 Add New Password")
        add_btn.setObjectName("addBtn")
        add_btn.clicked.connect(self._add_new_password)
        add_btn.setFixedHeight(40)
        layout.addWidget(add_btn)
        
        # Generate button
        gen_btn = QPushButton("✨ Generate Password")
        gen_btn.setObjectName("addBtn")
        gen_btn.clicked.connect(self._open_generator)
        gen_btn.setFixedHeight(40)
        layout.addWidget(gen_btn)
        
        panel.setLayout(layout)
        return panel
    
    def _create_right_panel(self):
        """Create right panel with details."""
        panel = QFrame()
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        
        title = QLabel("🎀 Password Details 🎀")
        title.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        title.setStyleSheet("color: #FF69B4;")
        layout.addWidget(title)
        
        # Form fields
        self.fields = {}
        
        # Site Name
        layout.addWidget(QLabel("Site Name:"))
        self.fields['site_name'] = QLineEdit()
        self.fields['site_name'].setReadOnly(True)
        layout.addWidget(self.fields['site_name'])
        
        # Username
        layout.addWidget(QLabel("Username:"))
        self.fields['username'] = QLineEdit()
        self.fields['username'].setReadOnly(True)
        layout.addWidget(self.fields['username'])
        
        # Password
        layout.addWidget(QLabel("Password:"))
        password_layout = QHBoxLayout()
        self.fields['password'] = QLineEdit()
        self.fields['password'].setReadOnly(True)
        self.fields['password'].setEchoMode(QLineEdit.EchoMode.Password)
        password_layout.addWidget(self.fields['password'])
        
        show_btn = QPushButton("👁️")
        show_btn.setMaximumWidth(40)
        show_btn.clicked.connect(self._toggle_password_visibility)
        password_layout.addWidget(show_btn)
        
        password_widget = QWidget()
        password_widget.setLayout(password_layout)
        layout.addWidget(password_widget)
        
        # Notes
        layout.addWidget(QLabel("Notes:"))
        self.fields['notes'] = QTextEdit()
        self.fields['notes'].setReadOnly(True)
        self.fields['notes'].setMaximumHeight(100)
        layout.addWidget(self.fields['notes'])
        
        layout.addSpacing(20)
        
        # Action buttons
        buttons_layout = QHBoxLayout()
        
        self.copy_btn = QPushButton("📋 Copy Password")
        self.copy_btn.clicked.connect(self._copy_password)
        self.copy_btn.setEnabled(False)
        buttons_layout.addWidget(self.copy_btn)
        
        self.edit_btn = QPushButton("✏️ Edit")
        self.edit_btn.clicked.connect(self._edit_password)
        self.edit_btn.setEnabled(False)
        buttons_layout.addWidget(self.edit_btn)
        
        self.delete_btn = QPushButton("🗑️ Delete")
        self.delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #FFB6C1;
            }
            QPushButton:hover {
                background-color: #FF69B4;
            }
        """)
        self.delete_btn.clicked.connect(self._delete_password)
        self.delete_btn.setEnabled(False)
        buttons_layout.addWidget(self.delete_btn)
        
        layout.addLayout(buttons_layout)
        layout.addStretch()
        
        panel.setLayout(layout)
        return panel
    
    def _load_passwords(self):
        """Load all passwords into the list."""
        self.password_list.clear()
        passwords = self.db.get_all_passwords()
        
        for password_id, site_name, username, created_at in passwords:
            item = QListWidgetItem(f"{site_name} ({username})")
            item.setData(Qt.ItemDataRole.UserRole, password_id)
            self.password_list.addItem(item)
    
    def _on_search(self, text):
        """Handle password search."""
        self.password_list.clear()
        
        if text.strip():
            results = self.db.search_passwords(text)
        else:
            results = self.db.get_all_passwords()
        
        for password_id, site_name, username, created_at in results:
            item = QListWidgetItem(f"{site_name} ({username})")
            item.setData(Qt.ItemDataRole.UserRole, password_id)
            self.password_list.addItem(item)
    
    def _on_password_select(self):
        """Handle password selection."""
        selected_items = self.password_list.selectedItems()
        if selected_items:
            password_id = selected_items[0].data(Qt.ItemDataRole.UserRole)
            self._show_password_details(password_id)
    
    def _show_password_details(self, password_id):
        """Display password details."""
        self.current_password_id = password_id
        details = self.db.get_password(password_id)
        
        if details:
            self.fields['site_name'].setText(details['site_name'])
            self.fields['username'].setText(details['username'])
            self.fields['password'].setText(details['password'])
            self.fields['notes'].setText(details['notes'])
            
            self.copy_btn.setEnabled(True)
            self.edit_btn.setEnabled(True)
            self.delete_btn.setEnabled(True)
    
    def _toggle_password_visibility(self):
        """Toggle password visibility."""
        if self.fields['password'].echoMode() == QLineEdit.EchoMode.Password:
            self.fields['password'].setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.fields['password'].setEchoMode(QLineEdit.EchoMode.Password)
    
    def _copy_password(self):
        """Copy password to clipboard."""
        password = self.fields['password'].text()
        if password:
            clipboard = QApplication.clipboard()
            clipboard.setText(password)
            QMessageBox.information(self, "Copied! 💖", "Password copied to clipboard!")
    
    def _add_new_password(self):
        """Add a new password."""
        dialog = PasswordDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            site_name, username, password, notes = dialog.get_data()
            try:
                self.db.add_password(site_name, username, password, notes)
                QMessageBox.information(self, "Success! 💖", f"Password for {site_name} saved!")
                self._load_passwords()
                self.search_box.clear()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save: {str(e)}")
    
    def _edit_password(self):
        """Edit the current password."""
        if not self.current_password_id:
            return
        
        dialog = PasswordDialog(self, 
                               self.fields['site_name'].text(),
                               self.fields['username'].text(),
                               self.fields['password'].text(),
                               self.fields['notes'].toPlainText())
        
        if dialog.exec() == QDialog.DialogCode.Accepted:
            site_name, username, password, notes = dialog.get_data()
            try:
                self.db.update_password(self.current_password_id, site_name, username, password, notes)
                QMessageBox.information(self, "Updated! 💖", "Password updated successfully!")
                self._load_passwords()
                self.search_box.clear()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to update: {str(e)}")
    
    def _delete_password(self):
        """Delete the current password."""
        if not self.current_password_id:
            return
        
        site_name = self.fields['site_name'].text()
        reply = QMessageBox.question(self, "Delete Password?", 
                                     f"Are you sure you want to delete '{site_name}'?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            try:
                self.db.delete_password(self.current_password_id)
                QMessageBox.information(self, "Deleted! 💖", "Password deleted!")
                
                # Clear fields
                for field in self.fields.values():
                    if isinstance(field, QLineEdit):
                        field.clear()
                    else:
                        field.clear()
                
                self.copy_btn.setEnabled(False)
                self.edit_btn.setEnabled(False)
                self.delete_btn.setEnabled(False)
                self.current_password_id = None
                
                self._load_passwords()
                self.search_box.clear()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete: {str(e)}")
    
    def _open_generator(self):
        """Open password generator."""
        dialog = GeneratorDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            password = dialog.get_password()
            self.fields['password'].setText(password)


class PasswordDialog(QDialog):
    """Dialog for adding/editing passwords."""
    
    def __init__(self, parent, site_name="", username="", password="", notes=""):
        super().__init__(parent)
        self.setWindowTitle("🎀 Password")
        self.setGeometry(200, 200, 400, 350)
        
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Site Name:"))
        self.site_input = QLineEdit()
        self.site_input.setText(site_name)
        layout.addWidget(self.site_input)
        
        layout.addWidget(QLabel("Username:"))
        self.username_input = QLineEdit()
        self.username_input.setText(username)
        layout.addWidget(self.username_input)
        
        layout.addWidget(QLabel("Password:"))
        self.password_input = QLineEdit()
        self.password_input.setText(password)
        layout.addWidget(self.password_input)
        
        layout.addWidget(QLabel("Notes:"))
        self.notes_input = QTextEdit()
        self.notes_input.setPlainText(notes)
        self.notes_input.setMaximumHeight(80)
        layout.addWidget(self.notes_input)
        
        layout.addSpacing(15)
        
        buttons_layout = QHBoxLayout()
        
        save_btn = QPushButton("Save")
        save_btn.clicked.connect(self.accept)
        buttons_layout.addWidget(save_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(cancel_btn)
        
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                color: #2c2c2c;
            }
            QLabel {
                color: #2c2c2c;
            }
            QLineEdit {
                border: 2px solid #FFB6D9;
                border-radius: 5px;
                padding: 8px;
                background-color: #ffffff;
                color: #2c2c2c;
            }
            QLineEdit:focus {
                border: 2px solid #FF69B4;
                background-color: #FFF0F5;
                color: #2c2c2c;
            }
            QTextEdit {
                border: 2px solid #FFB6D9;
                border-radius: 5px;
                padding: 8px;
                background-color: #ffffff;
                color: #2c2c2c;
            }
            QTextEdit:focus {
                border: 2px solid #FF69B4;
                background-color: #FFF0F5;
                color: #2c2c2c;
            }
            QPushButton {
                background-color: #FFB6D9;
                color: #2c2c2c;
                border: none;
                padding: 8px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #FF69B4;
                color: white;
            }
        """)
    
    def get_data(self):
        """Return form data."""
        return (self.site_input.text(), self.username_input.text(), 
                self.password_input.text(), self.notes_input.toPlainText())


class GeneratorDialog(QDialog):
    """Password generator dialog."""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle("✨ Password Generator")
        self.setGeometry(200, 200, 400, 250)
        self.password = ""
        
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Password Length:"))
        
        from PyQt6.QtWidgets import QSlider, QSpinBox
        
        self.length_spin = QSpinBox()
        self.length_spin.setMinimum(8)
        self.length_spin.setMaximum(32)
        self.length_spin.setValue(16)
        layout.addWidget(self.length_spin)
        
        self.uppercase_check = QLineEdit()
        self.uppercase_check.setText("Include uppercase: ✓")
        self.uppercase_check.setReadOnly(True)
        layout.addWidget(self.uppercase_check)
        
        self.lowercase_check = QLineEdit()
        self.lowercase_check.setText("Include lowercase: ✓")
        self.lowercase_check.setReadOnly(True)
        layout.addWidget(self.lowercase_check)
        
        self.digits_check = QLineEdit()
        self.digits_check.setText("Include digits: ✓")
        self.digits_check.setReadOnly(True)
        layout.addWidget(self.digits_check)
        
        self.special_check = QLineEdit()
        self.special_check.setText("Include special chars: ✓")
        self.special_check.setReadOnly(True)
        layout.addWidget(self.special_check)
        
        self.generated = QLineEdit()
        self.generated.setReadOnly(True)
        self.generated.setStyleSheet("background-color: #FFF0F5; font-weight: bold;")
        layout.addWidget(self.generated)
        
        buttons_layout = QHBoxLayout()
        
        gen_btn = QPushButton("Generate")
        gen_btn.clicked.connect(self._generate)
        buttons_layout.addWidget(gen_btn)
        
        copy_btn = QPushButton("Copy & Use")
        copy_btn.clicked.connect(self._copy_and_accept)
        buttons_layout.addWidget(copy_btn)
        
        layout.addLayout(buttons_layout)
        
        self.setLayout(layout)
        self.setStyleSheet("""
            QDialog {
                background-color: #ffffff;
                color: #2c2c2c;
            }
            QLabel {
                color: #2c2c2c;
            }
            QSpinBox {
                border: 2px solid #FFB6D9;
                border-radius: 5px;
                padding: 5px;
                background-color: #ffffff;
                color: #2c2c2c;
            }
            QLineEdit {
                border: 2px solid #FFB6D9;
                border-radius: 5px;
                padding: 8px;
                background-color: #ffffff;
                color: #2c2c2c;
            }
            QPushButton {
                background-color: #FFB6D9;
                color: #2c2c2c;
                border: none;
                padding: 8px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #FF69B4;
                color: white;
            }
        """)
        
        self._generate()
    
    def _generate(self):
        """Generate a password."""
        import string
        import secrets
        
        length = self.length_spin.value()
        char_pool = string.ascii_letters + string.digits + "!@#$%^&*()"
        self.password = "".join(secrets.choice(char_pool) for _ in range(length))
        self.generated.setText(self.password)
    
    def _copy_and_accept(self):
        """Copy and close."""
        clipboard = QApplication.clipboard()
        clipboard.setText(self.password)
        self.accept()
    
    def get_password(self):
        """Return the password."""
        return self.password


def main():
    app = QApplication(sys.argv)
    window = ModernPasswordManager()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
