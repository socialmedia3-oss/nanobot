"""
Database Security Best Practices - Python Reference Implementation
=================================================================
Contoh penerapan keamanan database dalam Python.
"""

import hashlib
import hmac
import os
import secrets
from base64 import b64encode, b64decode

# ============================================================
# 1. PASSWORD HASHING (menggunakan bcrypt / argon2)
# ============================================================

def hash_password_bcrypt(password: str) -> str:
    """Hash password menggunakan bcrypt (recommended)."""
    try:
        import bcrypt
        salt = bcrypt.gensalt(rounds=12)
        return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")
    except ImportError:
        raise RuntimeError("Install bcrypt: pip install bcrypt")


def verify_password_bcrypt(password: str, hashed: str) -> bool:
    """Verifikasi password terhadap hash bcrypt."""
    import bcrypt
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


# ============================================================
# 2. PARAMETERIZED QUERIES (Cegah SQL Injection)
# ============================================================

def get_user_safe(db_connection, username: str):
    """
    AMAN: Menggunakan parameterized query.
    Jangan pernah gunakan f-string atau .format() untuk query SQL.
    """
    cursor = db_connection.cursor()

    # BENAR - parameterized query
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    return cursor.fetchone()


def get_user_UNSAFE(db_connection, username: str):
    """
    BERBAHAYA: Contoh yang TIDAK BOLEH dilakukan.
    Rentan terhadap SQL Injection.
    """
    cursor = db_connection.cursor()

    # SALAH - jangan lakukan ini!
    # cursor.execute(f"SELECT * FROM users WHERE username = '{username}'")
    raise NotImplementedError("Jangan gunakan string interpolation untuk SQL!")


# ============================================================
# 3. ENKRIPSI DATA SENSITIF (Field-Level Encryption)
# ============================================================

def encrypt_sensitive_field(plaintext: str, key: bytes) -> str:
    """
    Enkripsi field sensitif menggunakan Fernet (AES-128-CBC).
    Key harus disimpan di environment variable, BUKAN di source code.
    """
    try:
        from cryptography.fernet import Fernet
        f = Fernet(key)
        return f.encrypt(plaintext.encode("utf-8")).decode("utf-8")
    except ImportError:
        raise RuntimeError("Install cryptography: pip install cryptography")


def decrypt_sensitive_field(encrypted: str, key: bytes) -> str:
    """Dekripsi field yang terenkripsi."""
    from cryptography.fernet import Fernet
    f = Fernet(key)
    return f.decrypt(encrypted.encode("utf-8")).decode("utf-8")


def generate_encryption_key() -> bytes:
    """Generate encryption key. Simpan di env var atau secret manager."""
    from cryptography.fernet import Fernet
    return Fernet.generate_key()


# ============================================================
# 4. KONEKSI DATABASE YANG AMAN (SSL/TLS)
# ============================================================

def create_secure_connection(
    host: str,
    port: int,
    database: str,
    user: str,
    password: str,
    ssl_ca: str,
):
    """
    Contoh koneksi PostgreSQL dengan SSL.
    Credentials harus dari environment variables.
    """
    try:
        import psycopg2
        return psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password,
            sslmode="verify-full",
            sslrootcert=ssl_ca,
        )
    except ImportError:
        raise RuntimeError("Install psycopg2: pip install psycopg2-binary")


def get_db_credentials_from_env() -> dict:
    """
    Ambil credentials dari environment variables.
    JANGAN hardcode credentials di source code.
    """
    required = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    credentials = {}
    for var in required:
        value = os.environ.get(var)
        if not value:
            raise EnvironmentError(f"Missing environment variable: {var}")
        credentials[var] = value
    return credentials


# ============================================================
# 5. INPUT VALIDATION
# ============================================================

def validate_email(email: str) -> bool:
    """Validasi format email sebelum menyimpan ke database."""
    import re
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def sanitize_input(value: str, max_length: int = 255) -> str:
    """Sanitasi input: trim whitespace dan batasi panjang."""
    if not isinstance(value, str):
        raise ValueError("Input harus berupa string")
    return value.strip()[:max_length]


# ============================================================
# 6. AUDIT LOGGING
# ============================================================

import logging
from datetime import datetime, timezone

audit_logger = logging.getLogger("audit")
audit_logger.setLevel(logging.INFO)


def log_data_access(user_id: str, table: str, action: str, details: str = ""):
    """Catat setiap akses data untuk audit trail."""
    audit_logger.info(
        "AUDIT | time=%s | user=%s | table=%s | action=%s | details=%s",
        datetime.now(timezone.utc).isoformat(),
        user_id,
        table,
        action,
        details,
    )


# ============================================================
# 7. SECURE TOKEN GENERATION (untuk API keys, session tokens)
# ============================================================

def generate_secure_token(length: int = 32) -> str:
    """Generate cryptographically secure random token."""
    return secrets.token_urlsafe(length)


def generate_api_key() -> str:
    """Generate API key dengan prefix untuk identifikasi."""
    return f"sk_{secrets.token_hex(32)}"


# ============================================================
# 8. RATE LIMITING (sederhana, in-memory)
# ============================================================

from collections import defaultdict
from time import time

_rate_limit_store: dict[str, list[float]] = defaultdict(list)


def check_rate_limit(
    identifier: str, max_requests: int = 100, window_seconds: int = 60
) -> bool:
    """
    Cek apakah request masih dalam batas rate limit.
    Untuk production, gunakan Redis-based rate limiter.
    """
    now = time()
    window_start = now - window_seconds

    # Bersihkan request lama
    _rate_limit_store[identifier] = [
        t for t in _rate_limit_store[identifier] if t > window_start
    ]

    if len(_rate_limit_store[identifier]) >= max_requests:
        return False  # Rate limit exceeded

    _rate_limit_store[identifier].append(now)
    return True


# ============================================================
# RINGKASAN BEST PRACTICES
# ============================================================

SECURITY_CHECKLIST = """
Database Security Checklist:
============================
[1] Password di-hash dengan bcrypt/argon2 (BUKAN MD5/SHA1)
[2] Semua query menggunakan parameterized queries
[3] Data sensitif dienkripsi (at rest & in transit)
[4] Credentials disimpan di environment variables
[5] Koneksi database menggunakan SSL/TLS
[6] Input divalidasi sebelum masuk ke database
[7] Audit logging aktif untuk semua operasi data
[8] Rate limiting diterapkan untuk mencegah brute force
[9] Principle of least privilege untuk database users
[10] Backup terenkripsi dan diuji secara berkala
"""

if __name__ == "__main__":
    print(SECURITY_CHECKLIST)
