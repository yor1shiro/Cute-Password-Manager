import string
import secrets
import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
import tkinter.font as tkFont


class PasswordGeneratorWindow:
    """Password generator dialog window."""
    
    PINK_LIGHT = "#FFF0F5"
    PINK_MAIN = "#FFB6D9"
    PINK_DARK = "#FF69B4"
    WHITE = "#FFFFFF"
    TEXT_DARK = "#4A4A4A"
    
    def __init__(self, parent=None):
        self.dialog = Toplevel(parent) if parent else tk.Tk()
        self.dialog.title("🎀 Password Generator 🎀")
        self.dialog.geometry("400x350")
        self.dialog.configure(bg=self.PINK_LIGHT)
        
        # Fonts
        self.font_heading = tkFont.Font(family="Arial", size=12, weight="bold")
        self.font_normal = tkFont.Font(family="Arial", size=10)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create generator widgets."""
        # Title
        title = tk.Label(
            self.dialog,
            text="🎀 Strong Password Generator 🎀",
            font=self.font_heading,
            bg=self.PINK_MAIN,
            fg=self.TEXT_DARK,
            pady=10
        )
        title.pack(fill=tk.X)
        
        # Main frame
        main_frame = tk.Frame(self.dialog, bg=self.PINK_LIGHT)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Length slider
        tk.Label(main_frame, text="Password Length:", bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w")
        
        length_frame = tk.Frame(main_frame, bg=self.PINK_LIGHT)
        length_frame.pack(fill=tk.X, pady=5)
        
        self.length_var = tk.IntVar(value=16)
        length_slider = tk.Scale(
            length_frame,
            from_=8,
            to=32,
            orient=tk.HORIZONTAL,
            variable=self.length_var,
            bg=self.PINK_ACCENT,
            fg=self.TEXT_DARK,
            troughcolor=self.PINK_LIGHT
        )
        length_slider.pack(fill=tk.X, expand=True)
        
        self.length_label = tk.Label(length_frame, text="16 characters", bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal)
        self.length_label.pack(anchor="e")
        
        self.length_var.trace("w", lambda *args: self._update_length_label())
        
        # Options
        tk.Label(main_frame, text="Include:", bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w", pady=(15, 5))
        
        self.uppercase_var = tk.BooleanVar(value=True)
        tk.Checkbutton(main_frame, text="Uppercase (A-Z)", variable=self.uppercase_var, bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w")
        
        self.lowercase_var = tk.BooleanVar(value=True)
        tk.Checkbutton(main_frame, text="Lowercase (a-z)", variable=self.lowercase_var, bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w")
        
        self.digits_var = tk.BooleanVar(value=True)
        tk.Checkbutton(main_frame, text="Digits (0-9)", variable=self.digits_var, bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w")
        
        self.special_var = tk.BooleanVar(value=True)
        tk.Checkbutton(main_frame, text="Special (!@#$%^&*)", variable=self.special_var, bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w")
        
        # Password display
        tk.Label(main_frame, text="Generated Password:", bg=self.PINK_LIGHT, fg=self.TEXT_DARK, font=self.font_normal).pack(anchor="w", pady=(15, 5))
        
        password_frame = tk.Frame(main_frame, bg=self.WHITE, relief=tk.SUNKEN, bd=2)
        password_frame.pack(fill=tk.X)
        
        self.password_display = tk.Entry(
            password_frame,
            font=self.font_normal,
            bg=self.WHITE,
            fg=self.TEXT_DARK,
            state=tk.DISABLED
        )
        self.password_display.pack(fill=tk.X, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(main_frame, bg=self.PINK_LIGHT)
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        generate_btn = tk.Button(
            button_frame,
            text="Generate",
            command=self._generate_password,
            bg=self.PINK_MAIN,
            fg=self.TEXT_DARK,
            font=self.font_normal,
            padx=15,
            pady=5
        )
        generate_btn.pack(side=tk.LEFT, padx=5)
        
        copy_btn = tk.Button(
            button_frame,
            text="Copy",
            command=self._copy_password,
            bg=self.PINK_ACCENT,
            fg=self.TEXT_DARK,
            font=self.font_normal,
            padx=15,
            pady=5
        )
        copy_btn.pack(side=tk.LEFT, padx=5)
        
        close_btn = tk.Button(
            button_frame,
            text="Close",
            command=self.dialog.destroy,
            bg="#FFB6C1",
            fg=self.TEXT_DARK,
            font=self.font_normal,
            padx=15,
            pady=5
        )
        close_btn.pack(side=tk.LEFT, padx=5)
    
    def _update_length_label(self):
        """Update length display."""
        length = self.length_var.get()
        self.length_label.config(text=f"{length} characters")
    
    def _generate_password(self):
        """Generate a strong password."""
        length = self.length_var.get()
        
        # Build character pool
        char_pool = ""
        if self.uppercase_var.get():
            char_pool += string.ascii_uppercase
        if self.lowercase_var.get():
            char_pool += string.ascii_lowercase
        if self.digits_var.get():
            char_pool += string.digits
        if self.special_var.get():
            char_pool += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        if not char_pool:
            messagebox.showwarning("No Options", "Please select at least one character type!")
            return
        
        # Generate password
        password = "".join(secrets.choice(char_pool) for _ in range(length))
        
        # Display
        self.password_display.config(state=tk.NORMAL)
        self.password_display.delete(0, tk.END)
        self.password_display.insert(0, password)
        self.password_display.config(state=tk.DISABLED)
    
    def _copy_password(self):
        """Copy password to clipboard."""
        password = self.password_display.get()
        if password:
            self.dialog.clipboard_clear()
            self.dialog.clipboard_append(password)
            messagebox.showinfo("Copied", "Password copied to clipboard! 💖")
        else:
            messagebox.showwarning("Empty", "Generate a password first!")
    
    # Add missing attribute
    PINK_ACCENT = "#FFD1E8"


def main():
    """Run as standalone app."""
    root = tk.Tk()
    app = PasswordGeneratorWindow(parent=None)
    root.withdraw()
    root.mainloop()


if __name__ == "__main__":
    main()
