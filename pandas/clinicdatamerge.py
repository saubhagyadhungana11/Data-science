import pandas as pd

# 1. Two weekly appointment batches (same columns, for concat)
visits_wk1 = pd.DataFrame({
    "visit_id": [10, 11, 12],
    "patient_id": [201, 202, 203],
    "doctor_id": [1, 2, 1],
})

visits_wk2 = pd.DataFrame({
    "visit_id": [13, 14],
    "patient_id": [202, 204],
    "doctor_id": [3, 2],
})

# 2. Patient and doctor tables (for merge)
patients = pd.DataFrame({
    "patient_id": [201, 202, 203, 205],
    "patient_name": ["Nabin", "Puja", "Ramesh", "Sabina"],
    "city": ["Kathmandu", "Lalitpur", "Bhaktapur", "Kathmandu"],
})

doctors = pd.DataFrame({
    "doctor_id": [1, 2, 3, 4],
    "doctor_name": ["Dr. Shrestha", "Dr. Karki", "Dr. Lama", "Dr. Joshi"],
    "specialty": ["General", "Dermatology", "Pediatrics", "Orthopedics"],
})

# 3. Indexed tables (for join)
patient_plans = pd.DataFrame(
    {"plan": ["Basic", "Plus", "Basic"]},
    index=[201, 202, 203],
)

patient_balances = pd.DataFrame(
    {"due_npr": [500, 1200, 300]},
    index=[201, 203, 204],
)

# concat(): Combine visits_wk1 and visits_wk2 vertically into all_visits 
# with ignore_index=True.

all_visits = pd.concat([visits_wk1,visits_wk2],ignore_index=True)
print(all_visits)

# merge(): Perform a left merge of all_visits with patients on patient_id, 
# then merge that result with doctors on doctor_id (using a left merge as well).

step_1 = pd.merge(all_visits,patients,on="patient_id",how="left")
step_2 = pd.merge(step_1,doctors,on="doctor_id",how="left")
print(step_2)

# join(): Join patient_plans with patient_balances on their index using 
# how="left", and also test how="outer" to see every patient index from 
# both tables.

join_patient = patient_plans.join(patient_balances,how="left")
join_patient_index = patient_plans.join(patient_balances,how="outer")
print(join_patient)
print(join_patient_index)
    
