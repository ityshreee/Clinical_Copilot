"""Synthetic demo records only."""
PATIENTS = {
 "SYN-001": [("A1","condition","Atrial fibrillation.",None),
   ("A2","medication","Warfarin 5 mg once daily.","warfarin"),
   ("A3","medication","Naproxen 250 mg twice daily for knee pain.","naproxen"),
   ("A4","allergy","Penicillin: urticaria.","penicillin"),
   ("A5","lab","INR 3.4.",None),
   ("A6","note","Reports gum bleeding when brushing.",None)],
 "SYN-002": [("B1","condition","Hypertension.",None),
   ("B2","medication","Lisinopril 10 mg once daily.","lisinopril"),
   ("B3","medication","Spironolactone 25 mg once daily.","spironolactone"),
   ("B4","lab","Serum potassium 5.3 mmol/L.",None),
   ("B5","note","Reports occasional dizziness.",None)]}

PATIENTS["SYN-001"] += [('A10', 'condition', 'Type 2 diabetes mellitus.', None), ('A11', 'lab', 'HbA1c 7.1 percent.', None), ('A12', 'lab', 'Haemoglobin 11.2 g/dL.', None), ('A13', 'note', 'Right knee osteoarthritis; pain worse on stairs.', None), ('A14', 'note', 'Lives alone; daughter visits weekly.', None), ('A15', 'lab', 'Serum creatinine 1.1 mg/dL.', None), ('A16', 'note', 'Blood pressure 128/78 mmHg.', None), ('A17', 'note', 'Influenza vaccine given.', None), ('A18', 'condition', 'Cataract, left eye.', None)]
PATIENTS["SYN-002"] += [('B10', 'lab', 'Serum creatinine 1.4 mg/dL.', None), ('B11', 'note', 'Blood pressure 146/92 mmHg.', None), ('B12', 'condition', 'Chronic kidney disease stage 3.', None), ('B13', 'lab', 'Serum sodium 137 mmol/L.', None), ('B14', 'note', 'Walks 20 minutes daily.', None), ('B15', 'note', 'Using a salt substitute at home.', None), ('B16', 'lab', 'Fasting glucose 96 mg/dL.', None), ('B17', 'note', 'Ankle swelling not present.', None), ('B18', 'condition', 'Seasonal allergic rhinitis.', None)]
