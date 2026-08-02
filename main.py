import mysql.connector
from mysql.connector import Error

def create_connection():
    """Establish and return a database connection."""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="21057",  # আপনার MySQL পাসওয়ার্ড
            database="diu_matrimony"
        )
        if connection.is_connected():
            print("[+] Successfully connected to the database.")
            return connection
    except Error as e:
        print(f"[-] Error while connecting to MySQL: {e}")
        return None

def main():
    print("="*40)
    print("   Welcome to DIU Matrimony System   ")
    print("="*40)
    
    # টেস্টিং কানেকশন
    db_connection = create_connection()
    
    if db_connection:
        # আমরা পরে এখানে মেনু-ড্রিভেন লুপ (Menu loop) যোগ করব
        db_connection.close()
        print("[+] Connection closed automatically.")

if __name__ == "__main__":
    main()