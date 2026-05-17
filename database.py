# =========================================================
# DATABASE MANAGEMENT LAYER
# File: /home/a/suyubdc/database.py
# Purpose: Handles all SQLite interactions (read, write, update).
# Schema: Must store user stats, config, word lists, and vocabulary.
# =========================================================

import sqlite3
import os

DB_NAME = "vocab_data.db"
DB_PATH = os.path.join("..", "suyubdc", DB_NAME)

def get_connection():
    """Establishes and returns a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)

def initialize_database():
    """
    Initializes the entire database schema based on the comprehensive requirements.
    This function must be called first.
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # 1. User Stats (For 1.2 - Dashboard Metrics)
        # Tracks overall performance and daily tracking.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS UserStats (
                id INTEGER PRIMARY KEY,
                total_words_practiced INTEGER DEFAULT 0,
                mastery_count INTEGER DEFAULT 0,
                -- Daily stat tracking (can scale this dynamically or track by day/year)
                last_week_correct_count INTEGER DEFAULT 0,
                last_week_total_count INTEGER DEFAULT 0,
                last_week_accuracy_pct REAL DEFAULT 100.0
            )
        """)

        # 2. Configuration (For 1.1.1 - Global Settings)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Config (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """)
        # Insert default structure for required settings
        cursor.execute("INSERT OR REPLACE INTO Config (key, value) VALUES (?, ?)", 
                       ('res_base_url', 'https://bdc.liandshan.top/res_base (https://bdc.liandshan.top/res_base)'))
        cursor.execute("INSERT OR REPLACE INTO Config (key, value) VALUES (?, ?)", 
                       ('word_list_base_url', 'https://bdc.liandshan.top/word_list_base (https://bdc.liandshan.top/word_list_base)'))


        # 3. Vocabulary (The main word dictionary - From 1.5)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Vocabulary (
                word_key TEXT PRIMARY KEY, -- E.g., word_list_name_key
                english_word TEXT,         -- {word_content}
                chinese_word TEXT,         -- {word_content_1}
                pinyin TEXT,               -- {word_content_phonic_symbol}
                sentence_pool TEXT,        -- Comma-separated list of sentence IDs
                sentence_pool_1 TEXT,
                sentence_pool_2 TEXT,
                -- Full audio/image links are derived from word_key and config, but storing them here initially is safer.
                img_base_url TEXT,          
                audio_base_url TEXT
            )
        """)
        
        # 4. Word List Metadata (For 1.5 - Selection dropdown)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS WordListMetadata (
                word_list_name_key TEXT PRIMARY KEY,
                word_list_name TEXT,
                language1_type TEXT,       -- target language code
                language2_type TEXT        -- native language code
            )
        """)
        
        # 5. The Main Vocabulary Table (Detailed fields)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS WordDetail (
                word_key TEXT,
                word_id INTEGER PRIMARY KEY AUTOINCREMENT,
                english_word TEXT,
                chinese_word TEXT,
                phonic_symbol TEXT,
                sentence_field_1 TEXT,
                sentence_field_2 TEXT,
                sentence_field_3 TEXT,
                -- To handle the complex 9-field structure from 1.5
                ALL_SENTENCES TEXT, 
                ALL_C_SENTENCES TEXT,
                FOREIGN KEY (word_key) REFERENCES Vocabulary(word_key)
            )
        """)

        # 6. User Practice Tracking (For mastery level tracking)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS UserWords (
                word_key TEXT,
                attempt_count INTEGER DEFAULT 0,
                correct_attempts INTEGER DEFAULT 0,
                last_reviewed_date TEXT, -- Use 'YYYY-MM-DD' for date comparisons
                FOREIGN KEY (word_key) REFERENCES Vocabulary(word_key)
            )
        """)

        print("Database initialized successfully with required tables.")
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite Error during initialization: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    print("--- Running Database Initialization ---")
    initialize_database()
    print("--------------------------------------")
