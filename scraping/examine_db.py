import sqlite3
import json

def examine_database():
    conn = sqlite3.connect('mediplast_final.db')
    cursor = conn.cursor()
    
    # Get all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables:", [table[0] for table in tables])
    
    # Examine each table structure and sample data
    for table in tables:
        table_name = table[0]
        print(f"\n=== {table_name} ===")
        
        # Get table schema
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()
        print("Columns:")
        for col in columns:
            print(f"  {col[1]} ({col[2]})")
        
        # Get sample data
        cursor.execute(f"SELECT * FROM {table_name} LIMIT 3;")
        rows = cursor.fetchall()
        print(f"Sample data ({len(rows)} rows):")
        for row in rows:
            print(f"  {row}")
    
    conn.close()

if __name__ == "__main__":
    examine_database()
