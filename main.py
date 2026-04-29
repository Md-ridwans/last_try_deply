from hospital_reception import HospitalReception
from general_patient import GeneralPatien
from emergency_patient import EmergencyPatient
from surgery_patient import SurgeryPatient

reception = HospitalReception()
reception.admit_patient("Rahim")
reception.admit_patient("kahim","Cardiology")
reception.admit_patient("sahim","Orthopedics","INS-2024-2023")
print("\n")

Patients = [
    GeneralPatien("Rahim",101,"FEVER,cough"),
    EmergencyPatient("KArim",102,"cardia Arrest"),
    SurgeryPatient("Fatema",103,"Appendectomy","DR.Khan")

]

for patient in Patients:
    
    patient.generate_report()
    