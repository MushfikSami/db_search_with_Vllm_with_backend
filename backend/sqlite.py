import sqlite3
import random

# Connect to database
conn = sqlite3.connect('../data/students.db')
cursor = conn.cursor()

# Create table
cursor.execute('''CREATE TABLE IF NOT EXISTS Students 
               (StudentID INTEGER, FirstName TEXT, LastName TEXT, Major TEXT, GPA REAL)''')

first_names = ["Liam", "Olivia", "Noah", "Emma", "Oliver", "Ava", "Elijah", "Sophia"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller"]
majors = ["Computer Science", "Biology", "Psychology", "Economics", "Physics"]

# Generate 100 records
for i in range(100):
    cursor.execute("INSERT INTO Students VALUES (?, ?, ?, ?, ?)", 
                  (100 + i, random.choice(first_names), random.choice(last_names), 
                   random.choice(majors), round(random.uniform(2.0, 4.0), 2)))

conn.commit()
conn.close()
print("Database 'students.db' created successfully with 100 records.")