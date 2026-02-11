import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to database
conn = sqlite3.connect('../database/healthcare.db')

# Load data
appointments = pd.read_sql("SELECT * FROM appointments", conn)
patients = pd.read_sql("SELECT * FROM patients", conn)
doctors = pd.read_sql("SELECT * FROM doctors", conn)

# Merge data
data = appointments.merge(patients, on='patient_id')
data = data.merge(doctors, on='doctor_id')

# 1. No-show rate
no_show_rate = (data['status'] == 'No-Show').mean() * 100
print("No-show Rate: {:.2f}%".format(no_show_rate))

# 2. Appointments per doctor
doctor_load = data.groupby('doctor_id')['appointment_id'].count()
print("\nAppointments per Doctor:\n", doctor_load)

# Plot doctor workload
doctor_load.plot(kind='bar')
plt.title("Appointments per Doctor")
plt.xlabel("Doctor ID")
plt.ylabel("Number of Appointments")
plt.show()

# 3. Appointment status distribution
status_counts = data['status'].value_counts()
status_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Appointment Status Distribution")
plt.show()

# 4. Peak appointment dates
data['appointment_date'] = pd.to_datetime(data['appointment_date'])
daily = data.groupby('appointment_date')['appointment_id'].count()

daily.plot()
plt.title("Daily Appointment Trend")
plt.xlabel("Date")
plt.ylabel("Appointments")
plt.show()

conn.close()
