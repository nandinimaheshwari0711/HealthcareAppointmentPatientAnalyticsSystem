import sqlite3
import random
from datetime import datetime, timedelta

# Connect to database
conn = sqlite3.connect('../database/healthcare.db')
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS patients (
    patient_id INTEGER PRIMARY KEY,
    age INTEGER,
    gender TEXT,
    city TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS doctors (
    doctor_id INTEGER PRIMARY KEY,
    specialization TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS appointments (
    appointment_id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    status TEXT
)
''')

# Insert sample patients
cities = ['Delhi', 'Jaipur', 'Mumbai', 'Pune']
genders = ['Male', 'Female']

for i in range(1, 101):
    cursor.execute("INSERT INTO patients VALUES (?, ?, ?, ?)",
                   (i, random.randint(18, 70),
                    random.choice(genders),
                    random.choice(cities)))

# Insert doctors
specializations = ['Cardiology', 'Dermatology', 'Orthopedic', 'General']
for i in range(1, 6):
    cursor.execute("INSERT INTO doctors VALUES (?, ?)",
                   (i, random.choice(specializations)))

# Insert appointments
statuses = ['Completed', 'Cancelled', 'No-Show']

start_date = datetime(2025, 1, 1)

for i in range(1, 501):
    date = start_date + timedelta(days=random.randint(0, 60))
    cursor.execute("INSERT INTO appointments VALUES (?, ?, ?, ?, ?)",
                   (i,
                    random.randint(1, 100),
                    random.randint(1, 5),
                    date.strftime('%Y-%m-%d'),
                    random.choice(statuses)))

conn.commit()
conn.close()

print("Database and sample data created successfully!")
