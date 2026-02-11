analysis_queries.sql

SELECT COUNT(*) AS total_appointments
FROM appointments;

SELECT 
    ROUND(
        SUM(CASE WHEN status = 'No-Show' THEN 1 ELSE 0 END) * 100.0 
        / COUNT(*), 2
    ) AS no_show_percentage
FROM appointments;


SELECT doctor_id, COUNT(*) AS total_appointments
FROM appointments
GROUP BY doctor_id
ORDER BY total_appointments DESC;


SELECT doctor_id, SUM(consultation_fee) AS revenue
FROM appointments
WHERE status = 'Completed'
GROUP BY doctor_id;

SELECT p.city, COUNT(*) AS total
FROM appointments a
JOIN patients p ON a.patient_id = p.patient_id
GROUP BY p.city;


No Show % = 
DIVIDE(
    COUNTROWS(FILTER(Appointments, Appointments[status] = "No-Show")),
    COUNTROWS(Appointments)
)
