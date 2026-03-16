import sqlite3
from config import DB_PATH


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            age_group TEXT NOT NULL,
            investment_horizon TEXT NOT NULL,
            risk_tolerance TEXT NOT NULL,
            investment_goal TEXT NOT NULL,
            risk_profile TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fund_metrics_cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fund_name TEXT UNIQUE NOT NULL,
            volatility REAL,
            sharpe_ratio REAL,
            max_drawdown REAL,
            cagr REAL,
            risk_score REAL,
            risk_category TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
