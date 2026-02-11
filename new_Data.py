import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("healthcare.db")
cursor = conn.cursor()

# Drop tables if exist
cursor.execute("DROP TABLE IF EXISTS patients")
cursor.execute("DROP TABLE IF EXISTS doctors")
cursor.execute("DROP TABLE IF EXISTS appointments")

# Create tables
cursor.execute("""
CREATE TABLE patients (
    patient_id INTEGER PRIMARY KEY,
    age INTEGER,
    gender TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE doctors (
    doctor_id INTEGER PRIMARY KEY,
    specialization TEXT
)
""")

cursor.execute("""
CREATE TABLE appointments (
    appointment_id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    status TEXT,
    consultation_fee INTEGER
)
""")

# Sample values
cities = ['Delhi','Jaipur','Mumbai','Pune','Ahmedabad']
genders = ['Male','Female']
specializations = ['Cardiology','Orthopedic','Dermatology','General','Neurology']
statuses = ['Completed','Cancelled','No-Show']

# Insert Patients (300)
for i in range(1, 301):
    cursor.execute("INSERT INTO patients VALUES (?, ?, ?, ?)",
                   (i,
                    random.randint(18, 75),
                    random.choice(genders),
                    random.choice(cities)))

# Insert Doctors (20)
for i in range(1, 21):
    cursor.execute("INSERT INTO doctors VALUES (?, ?)",
                   (i, random.choice(specializations)))

# Insert Appointments (2000)
start_date = datetime(2025, 1, 1)

for i in range(1, 2001):
    date = start_date + timedelta(days=random.randint(0, 180))
    cursor.execute("INSERT INTO appointments VALUES (?, ?, ?, ?, ?, ?)",
                   (i,
                    random.randint(1, 300),
                    random.randint(1, 20),
                    date.strftime('%Y-%m-%d'),
                    random.choice(statuses),
                    random.randint(300, 1500)))

conn.commit()
conn.close()

print("Database created with 2000 appointments.")
