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
    
    db_connection = create_connection()
    
    if db_connection:
        # মেনু-ড্রিভেন লুপ শুরু
        while True:
            print("\n--- Main Menu ---")
            print("1. Register ")
            print("2. Login ")
            print("3. Exit ")
            
            choice = input("Press (1/2/3): ")
            
            if choice == '1':
                print("[*] Registration system coming soon...")
            elif choice == '2':
                print("[*] Login system coming soon...")
            elif choice == '3':
                print("Thank you for using DIU Matrimony System. Goodbye!")
                break  # লুপ ভেঙে বের হয়ে যাবে
            else:
                print("[-] ভুল ইনপুট! দয়া করে 1, 2, অথবা 3 নির্বাচন করুন।")
        
        db_connection.close()
        print("[+] Connection closed automatically.")

if __name__ == "__main__":
    main()