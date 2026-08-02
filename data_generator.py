import mysql.connector
import hashlib
from mysql.connector import Error

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_dummy_data():
    # সবার ডিফল্ট পাসওয়ার্ড '12345'
    default_password = hash_password("12345")
    
    # 20 Students Data: (Name, Student ID, Password, Department, Batch, Gender, Hometown, Lifestyle Bio)
    students = [
        # --- Software Engineering (SWE) - Code 35 ---
        ("Nusrat Jahan", "252-35-101", default_password, "Software Engineering", "45", "Female", "Noakhali", "Sleep: 10 PM to 5 AM | Hobbies: Watching Anime, UI/UX Design | Food: Oats, Masala Tea | Goals: Data Science"),
        ("Rakib Hasan", "252-35-102", default_password, "Software Engineering", "45", "Male", "Dhaka", "Sleep: 2 AM to 10 AM | Hobbies: Gaming, Competitive Programming | Food: Fast Food | Goals: Cyber Security"),
        ("Sumaiya Akter", "241-35-205", default_password, "Software Engineering", "42", "Female", "Dhaka", "Sleep: 11 PM to 6 AM | Hobbies: Coding, Reading books | Food: Biryani, Coffee | Goals: Software Architect"),
        ("Mahmudul Islam", "261-35-316", default_password, "Software Engineering", "47", "Male", "Sylhet", "Sleep: 12 AM to 7 AM | Hobbies: Anime, Traveling | Food: Masala Tea, Snacks | Goals: AI Engineer"),
        
        # --- Computer Science & Engineering (CSE) - Code 15 ---
        ("Sadia Rahman", "251-15-401", default_password, "Computer Science & Engineering", "65", "Female", "Comilla", "Sleep: 10 PM to 5 AM | Hobbies: Anime, Competitive programming | Food: Oats, Fruits | Goals: Machine Learning"),
        ("Tanvir Ahmed", "233-15-502", default_password, "Computer Science & Engineering", "60", "Male", "Chittagong", "Sleep: 1 AM to 8 AM | Hobbies: Football, Coding | Food: Burger, Coke | Goals: Backend Developer"),
        ("Fariha Chowdhury", "242-15-603", default_password, "Computer Science & Engineering", "62", "Female", "Noakhali", "Sleep: 12 AM to 6 AM | Hobbies: Tech blogs, Anime | Food: Chickpeas, Tea | Goals: Cloud DevOps"),
        
        # --- Business Administration (BBA) - Code 11 ---
        ("Imran Khan", "253-11-101", default_password, "Business Administration", "55", "Male", "Dhaka", "Sleep: 11 PM to 7 AM | Hobbies: Networking, Photography | Food: Coffee, Sandwiches | Goals: Entrepreneur"),
        ("Ayesha Siddiqua", "261-11-202", default_password, "Business Administration", "58", "Female", "Noakhali", "Sleep: 10 PM to 6 AM | Hobbies: Reading Novels, Traveling | Food: Masala Tea, Traditional Food | Goals: HR Manager"),
        ("Sajid Hossain", "241-11-303", default_password, "Business Administration", "50", "Male", "Sylhet", "Sleep: 12 AM to 8 AM | Hobbies: Stock Market, Cricket | Food: Kacchi Biryani | Goals: Finance Analyst"),
        
        # --- Pharmacy - Code 29 ---
        ("Jannatul Ferdous", "252-29-105", default_password, "Pharmacy", "30", "Female", "Chittagong", "Sleep: 11 PM to 6 AM | Hobbies: Gardening, Watching Medical Dramas | Food: Healthy Food, Salads | Goals: Clinical Pharmacist"),
        ("Mehedi Hasan", "233-29-206", default_password, "Pharmacy", "27", "Male", "Dhaka", "Sleep: 1 AM to 8 AM | Hobbies: Cycling, Movies | Food: Fast Food | Goals: Research Scientist"),
        
        # --- English (BA) - Code 10 ---
        ("Nadia Islam", "261-10-101", default_password, "English", "40", "Female", "Rajshahi", "Sleep: 10 PM to 6 AM | Hobbies: Poetry, Anime | Food: Coffee, Pastry | Goals: Professor"),
        ("Tarek Rahman", "252-10-202", default_password, "English", "38", "Male", "Noakhali", "Sleep: 12 AM to 7 AM | Hobbies: Debating, Writing | Food: Tea, Biscuits | Goals: Journalist"),
        
        # --- Electrical & Electronic Engineering (EEE) - Code 33 ---
        ("Rafiqul Islam", "241-33-301", default_password, "Electrical & Electronic Eng", "52", "Male", "Comilla", "Sleep: 1 AM to 7 AM | Hobbies: Robotics, Gaming | Food: Biryani | Goals: Hardware Engineer"),
        ("Mst. Fatima", "252-33-402", default_password, "Electrical & Electronic Eng", "54", "Female", "Dhaka", "Sleep: 11 PM to 5 AM | Hobbies: DIY Projects, Anime | Food: Oats, Tea | Goals: VLSI Design"),
        
        # --- Computing & Information System (CIS) - Code 16 ---
        ("Ariful Islam", "261-16-101", default_password, "Computing & Information System", "20", "Male", "Chittagong", "Sleep: 2 AM to 9 AM | Hobbies: Web Surfing, Gaming | Food: Pizza | Goals: System Analyst"),
        
        # --- Law - Code 22 ---
        ("Tasnim Alam", "242-22-201", default_password, "Law", "35", "Female", "Sylhet", "Sleep: 11 PM to 6 AM | Hobbies: Reading Cases, Debating | Food: Traditional Food | Goals: Corporate Lawyer"),
        ("Shafiqur Rahman", "251-22-302", default_password, "Law", "37", "Male", "Dhaka", "Sleep: 12 AM to 7 AM | Hobbies: Politics, News | Food: Coffee | Goals: Magistrate"),
        
        # --- Nutrition & Food Engineering (NFE) - Code 34 ---
        ("Sabrina Sultana", "253-34-101", default_password, "Nutrition & Food Engineering", "25", "Female", "Noakhali", "Sleep: 10 PM to 5 AM | Hobbies: Cooking, Anime | Food: Chia Seeds, Oats | Goals: Dietitian")
    ]
    
    return students

def seed_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="21057",  # আপনার ডাটাবেস পাসওয়ার্ড
            database="diu_matrimony"
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            students = create_dummy_data()
            
            sql = """
            INSERT INTO users (name, student_id, password, department, batch, gender, hometown, lifestyle_bio)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            # আগের কোনো টেস্ট ডাটা থাকলে তা ডিলিট না করেই নতুনগুলো যোগ করবে
            inserted_count = 0
            for student in students:
                try:
                    cursor.execute(sql, student)
                    inserted_count += 1
                except Error as err:
                    # যদি student_id আগে থেকেই থাকে, তবে স্কিপ করবে
                    print(f"[-] Skipped {student[1]}: {err.msg}")
                    
            connection.commit()
            print(f"\n[+] Successfully added {inserted_count} dummy students to the database!")
            
    except Error as e:
        print(f"[-] Database Error: {e}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    print("--- 🚀 Seeding Database with 20 DIU Students ---")
    seed_database()