import os
import sqlite3
from datetime import datetime
from cryptography.fernet import Fernet


class PasswordEncryption:
    """Handle encryption and decryption of passwords."""
    
    def __init__(self, key_file="encryption.key"):
        self.key_file = key_file
        self.cipher = None
        self._load_or_create_key()
    
    def _load_or_create_key(self):
        """Load existing key or create a new one."""
        if os.path.exists(self.key_file):
            with open(self.key_file, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
        
        self.cipher = Fernet(key)
    
    def encrypt(self, password: str) -> bytes:
        """Encrypt a password."""
        return self.cipher.encrypt(password.encode())
    
    def decrypt(self, encrypted_password: bytes) -> str:
        """Decrypt a password."""
        return self.cipher.decrypt(encrypted_password).decode()


class PasswordDatabase:
    """Handle password storage and retrieval."""
    
    def __init__(self, db_file="passwords.db", encryption=None):
        self.db_file = db_file
        self.encryption = encryption
        self._init_database()
    
    def _init_database(self):
        """Initialize the database with the passwords table."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS passwords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                site_name TEXT NOT NULL,
                username TEXT NOT NULL,
                password BLOB NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                notes TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_password(self, site_name: str, username: str, password: str, notes: str = ""):
        """Add a new password to the database."""
        encrypted_password = self.encryption.encrypt(password)
        
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO passwords (site_name, username, password, notes)
            VALUES (?, ?, ?, ?)
        ''', (site_name, username, encrypted_password, notes))
        
        conn.commit()
        conn.close()
    
    def get_all_passwords(self):
        """Retrieve all password entries."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, site_name, username, created_at FROM passwords ORDER BY site_name')
        results = cursor.fetchall()
        
        conn.close()
        return results
    
    def get_password(self, password_id: int) -> dict:
        """Retrieve a specific password entry."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('SELECT site_name, username, password, notes FROM passwords WHERE id = ?', (password_id,))
        result = cursor.fetchone()
        
        conn.close()
        
        if result:
            site_name, username, encrypted_password, notes = result
            decrypted_password = self.encryption.decrypt(encrypted_password)
            return {
                'site_name': site_name,
                'username': username,
                'password': decrypted_password,
                'notes': notes
            }
        return None
    
    def delete_password(self, password_id: int):
        """Delete a password entry."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM passwords WHERE id = ?', (password_id,))
        
        conn.commit()
        conn.close()
    
    def search_passwords(self, query: str):
        """Search for passwords by site name or username."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        query = f"%{query}%"
        cursor.execute('''
            SELECT id, site_name, username, created_at FROM passwords 
            WHERE site_name LIKE ? OR username LIKE ?
            ORDER BY site_name
        ''', (query, query))
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def update_password(self, password_id: int, site_name: str, username: str, password: str, notes: str = ""):
        """Update a password entry."""
        encrypted_password = self.encryption.encrypt(password)
        
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE passwords 
            SET site_name = ?, username = ?, password = ?, notes = ?
            WHERE id = ?
        ''', (site_name, username, encrypted_password, notes, password_id))
        
        conn.commit()
        conn.close()
