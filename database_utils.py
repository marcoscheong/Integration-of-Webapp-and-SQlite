import sqlite3
from flask import session

DB_FILENAME = 'h2_computing.db'

def db_execute(sql_query: str, params=None):
    """
    Executes SQL queries with explicit error handling and 
    connection closing via finally block.
    """
    conn = None
    results = None
    try:
        conn = sqlite3.connect(DB_FILENAME)
        cursor = conn.cursor()
        
        if params:
            cursor.execute(sql_query, params)
        else:
            cursor.execute(sql_query)
            
        if sql_query.strip().upper().startswith("SELECT"):
            results = cursor.fetchall() #List of tuples 
        else:
            conn.commit()
            # rowcount returns the number of rows affected
            # (eg. insert, delete, update etc.)
            results = cursor.rowcount 
            
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        # Use -1 to indicate a structural/syntax error
        results = -1
    finally:
        if conn:
            conn.close()
            
    return results

def authenticate(username, password):
    """
    Authenticates usename and password against the database
    """
    # TASK 1: Check username and password against the values in the database
    # and return True if a match is found, or False otherwise

    sql_query = """
            SELECT *
            FROM "admin"
            WHERE username = ?
            AND password= ?;
        """
    result = db_execute(sql_query, (username, password))
    return bool(result)

def is_logged_in() -> bool:
    return 'user' in session
