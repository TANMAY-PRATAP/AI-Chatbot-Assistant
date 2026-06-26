import sqlite3


def init_db():

    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        bot_response TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_chat(user_msg, bot_msg):

    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chat_logs (user_message, bot_response) VALUES (?, ?)",
        (user_msg, bot_msg)
    )

    conn.commit()
    conn.close()


def get_all_chats():

    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, user_message, bot_response, timestamp
    FROM chat_logs
    ORDER BY id DESC
    """)

    chats = cursor.fetchall()

    conn.close()

    return chats


def get_all_chats_for_export():

    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT user_message, bot_response, timestamp
    FROM chat_logs
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data