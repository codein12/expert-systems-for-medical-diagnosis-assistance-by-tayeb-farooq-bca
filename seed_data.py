from app import app, db
from models import User, Symptom, Disease, Rule, RuleCondition

def seed_medical_knowledge():
    with app.app_context():
        # Clear existing medical data
        db.session.query(RuleCondition).delete()
        db.session.query(Rule).delete()
        db.session.query(Disease).delete()
        db.session.query(Symptom).delete()
        db.session.commit()

        # --- Symptoms Data with Categories ---
        # (Head, Eyes, Ears, Nose/Throat, Chest, Lungs, Abdomen, Pelvic, Limbs/Skin, Systemic)
        symptoms_data = [
            # Head
            ('Severe Headache', 'Intense, throbbing pain in the head', 'Head'),
            ('Dull Headache', 'Steady, non-throbbing ache often felt as pressure', 'Head'),
            ('Cluster Pain', 'Sharp, stabbing pain around one eye', 'Head'),
            ('Dizziness', 'Feeling lightheaded or as if the room is spinning', 'Head'),
            ('Neck Stiffness', 'Difficulty moving the neck accompanied by pain', 'Head'),
            ('Confusion', 'Inability to think clearly or quickly', 'Head'),
            
            # Eyes
            ('Itchy Eyes', 'Irritation or redness in the eyes', 'Eyes'),
            ('Sensitivity to Light', 'Discomfort in bright environments', 'Eyes'),
            ('Blurred Vision', 'Lack of sharpness in eyesight', 'Eyes'),
            ('Red Eyes', 'Bloodshot appearance of the whites of the eyes', 'Eyes'),
            ('Watery Eyes', 'Excessive tear production', 'Eyes'),
            ('Eye Pressure', 'Feeling of fullness or tension in the eye', 'Eyes'),
            
            # Ears
            ('Ear Pain', 'Pain or discomfort inside the ear', 'Ears'),
            ('Hearing Loss', 'Temporary or partial reduction in hearing', 'Ears'),
            ('Ringing in Ears', 'Internal sound such as buzzing or whistling (Tinnitus)', 'Ears'),
            ('Ear Fullness', 'Feeling of pressure or blockage in the ear', 'Ears'),
            ('Fluid Discharge', 'Liquid leaking from the ear canal', 'Ears'),
            
            # Nose/Throat
            ('Sore Throat', 'Pain or irritation in the throat area', 'Nose/Throat'),
            ('Runny Nose', 'Excess mucus production from nasal passages', 'Nose/Throat'),
            ('Sneezing', 'Sudden, involuntary expulsion of air from nose', 'Nose/Throat'),
            ('Nasal Congestion', 'Stuffy nose or blocked nasal passages', 'Nose/Throat'),
            ('Pressure in Face', 'Feeling of fullness or pain in the sinuses', 'Nose/Throat'),
            ('Loss of Voice', 'Hoarseness or inability to speak (Laryngitis)', 'Nose/Throat'),
            ('Swollen Tonsils', 'Enlarged glands at the back of the throat', 'Nose/Throat'),
            
            # Chest (Heart/Lungs)
            ('Chest Pain', 'Discomfort or pressure in the chest area', 'Chest'),
            ('Rapid Heartbeat', 'Feeling like your heart is racing (Palpitations)', 'Chest'),
            ('Shortness of Breath', 'Difficulty breathing or feeling winded', 'Chest'),
            ('Wheezing', 'Whistling sound during breathing', 'Chest'),
            ('Cough', 'Dry or productive expelling of air from lungs', 'Chest'),
            ('Chest Tightness', 'Feeling of pressure or squeezing in the chest', 'Chest'),
            ('Yellow/Green Mucus', 'Discolored phlegm or nasal discharge', 'Chest'),
            
            # Abdomen
            ('Nausea', 'Feeling of sickness with an inclination to vomit', 'Abdomen'),
            ('Vomiting', 'Forceful expulsion of stomach contents', 'Abdomen'),
            ('Diarrhea', 'Frequent, loose, or watery bowel movements', 'Abdomen'),
            ('Abdominal Cramps', 'Pain or discomfort in the stomach region', 'Abdomen'),
            ('Heartburn', 'Burning sensation in the chest after eating', 'Abdomen'),
            ('Bloating', 'Feeling of fullness or swelling in the abdomen', 'Abdomen'),
            ('Lower Right Pain', 'Sharp pain in the lower right side of the abdomen', 'Abdomen'),
            ('Constipation', 'Infrequent or difficult bowel movements', 'Abdomen'),
            
            # Pelvic/Urinary
            ('Frequent Urination', 'Need to urinate more often than usual', 'Pelvic'),
            ('Painful Urination', 'Stinging or burning sensation during urination', 'Pelvic'),
            ('Pelvic Pain', 'Pain in the lower abdominal or pelvic area', 'Pelvic'),
            ('Irregular Periods', 'Changes in the timing or flow of menstrual cycles', 'Pelvic'),
            ('Excessive Thirst', 'Unusually high desire to drink water', 'Pelvic'),
            ('Back Pain', 'Pain in the lower or middle back area', 'Pelvic'),
            
            # Limbs/Skin
            ('Muscle Aches', 'General body pain or soreness', 'Limbs/Skin'),
            ('Dry Skin', 'Rough, itchy, or flaky skin', 'Limbs/Skin'),
            ('Excess Hair Growth', 'Growth of dark hair on face/body (Hirsutism)', 'Limbs/Skin'),
            ('Acne', 'Persistent skin breakouts', 'Limbs/Skin'),
            ('Thin Skin', 'Skin that bruises easily', 'Limbs/Skin'),
            ('Darkened Skin', 'Dark patches of skin (Hyperpigmentation)', 'Limbs/Skin'),
            ('Swollen Joints', 'Enlarged and painful joints', 'Limbs/Skin'),
            
            # Systemic/General
            ('Fever', 'Elevated body temperature above 38°C', 'Systemic'),
            ('Fatigue', 'Persistent feeling of tiredness', 'Systemic'),
            ('Loss of Taste/Smell', 'Inability to taste or smell', 'Systemic'),
            ('Weight Gain', 'Unexplained increase in weight', 'Systemic'),
            ('Weight Loss', 'Unexplained decrease in weight', 'Systemic'),
            ('Cold Intolerance', 'Unusual sensitivity to cold', 'Systemic'),
            ('Heat Intolerance', 'Unusual sensitivity to heat', 'Systemic'),
            ('Anxiety/Tremors', 'Nervousness or shaky hands', 'Systemic'),
            ('Chills', 'Shivering or feeling cold', 'Systemic'),
            ('High Blood Pressure', 'Elevated blood pressure readings', 'Systemic'),
            ('Salt Craving', 'Strong desire for salty foods', 'Systemic'),
            ('Moon Face', 'Rounded appearance of the face', 'Systemic')
        ]

        symptom_objs = {}
        for name, desc, cat in symptoms_data:
            s = Symptom(name=name, description=desc, category=cat)
            db.session.add(s)
            symptom_objs[name] = s
        db.session.commit()

        # --- Diseases Data ---
        diseases_data = [
            # Head (5)
            ('Migraine', 'Intense headache often with nausea.', 'Pain relievers and rest in dark room.'),
            ('Tension Headache', 'Band-like pressure around the head.', 'Stress management and over-the-counter meds.'),
            ('Cluster Headache', 'Piercing pain around one eye.', 'Oxygen therapy or specific medications.'),
            ('Meningitis', 'Inflammation of brain membranes.', 'URGENT: See a doctor immediately.'),
            ('Concussion', 'Brain injury from impact.', 'Rest and monitoring by a professional.'),
            
            # Eyes (5)
            ('Allergic Conjunctivitis', 'Red, itchy eyes from allergens.', 'Antihistamine eye drops.'),
            ('Dry Eye Syndrome', 'Insufficient tear production.', 'Artificial tears and hydration.'),
            ('Cataract', 'Clouding of the eye lens.', 'Consult an ophthalmologist for surgery.'),
            ('Glaucoma', 'Increased pressure in the eye.', 'URGENT: Specialist treatment required.'),
            ('Viral Conjunctivitis', 'Pink eye caused by virus.', 'Cool compresses and time to heal.'),
            
            # Ears (5)
            ('Otitis Media', 'Middle ear infection.', 'Warm compress or antibiotics.'),
            ('Tinnitus', 'Ringing or buzzing in ears.', 'Noise suppression or treating underlying cause.'),
            ('Swimmer\'s Ear', 'Outer ear infection.', 'Antibiotic ear drops.'),
            ('Labyrinthitis', 'Inner ear inflammation causing vertigo.', 'Anti-nausea meds and rest.'),
            ('Meniere\'s Disease', 'Inner ear disorder causing dizziness.', 'Dietary changes and specialist care.'),
            
            # Nose/Throat (5)
            ('Common Cold', 'Viral upper respiratory infection.', 'Rest and fluids.'),
            ('Sinusitis', 'Inflamed sinus cavities.', 'Decongestants and saline rinses.'),
            ('Strep Throat', 'Bacterial throat infection.', 'Antibiotics required.'),
            ('Tonsillitis', 'Inflamed tonsils.', 'Rest, fluids, or surgery if chronic.'),
            ('Laryngitis', 'Inflamed voice box.', 'Vocal rest and hydration.'),
            
            # Chest/Lungs/Heart (5)
            ('Asthma', 'Chronic airway inflammation.', 'Inhalers and trigger avoidance.'),
            ('Bronchitis', 'Inflamed bronchial tubes.', 'Hydration and rest.'),
            ('Pneumonia', 'Lungs filled with fluid.', 'Antibiotics or antiviral treatment.'),
            ('Angina', 'Reduced blood flow to heart.', 'Medication and lifestyle changes.'),
            ('Heart Attack', 'Blocked blood flow to heart.', 'URGENT: Call emergency services!'),
            
            # Abdomen (5)
            ('Gastroenteritis', 'Stomach flu.', 'Electrolytes and bland diet.'),
            ('GERD', 'Acid reflux.', 'Antacids and dietary changes.'),
            ('Gastritis', 'Stomach lining inflammation.', 'Avoid irritants like alcohol/spicy food.'),
            ('Appendicitis', 'Inflamed appendix.', 'URGENT: Surgical removal required.'),
            ('Food Poisoning', 'Contaminated food illness.', 'Hydration and rest.'),
            
            # Pelvic/Urinary (5)
            ('UTI', 'Urinary tract infection.', 'Antibiotics and water.'),
            ('Kidney Stones', 'Hard deposits in kidneys.', 'Hydration and pain management.'),
            ('Cystitis', 'Bladder inflammation.', 'Antibiotics and fluids.'),
            ('PCOS', 'Hormonal imbalance in women.', 'Lifestyle changes and hormonal therapy.'),
            ('Endometriosis', 'Uterine tissue growing outside.', 'Pain management or surgery.'),
            
            # Systemic/Hormonal (5)
            ('COVID-19', 'SARS-CoV-2 infection.', 'Isolation and monitoring.'),
            ('Influenza', 'The flu virus.', 'Rest and antivirals.'),
            ('Hypothyroidism', 'Underactive thyroid.', 'Hormone replacement therapy.'),
            ('Hyperthyroidism', 'Overactive thyroid.', 'Medication or specialist care.'),
            ('Type 2 Diabetes', 'High blood sugar levels.', 'Diet, exercise, and insulin if needed.'),
            ('Addison\'s Disease', 'Adrenal insufficiency.', 'Hormone replacement.'),
            ('Cushing\'s Syndrome', 'High cortisol levels.', 'Specialist medical intervention.')
        ]

        disease_objs = {}
        for name, desc, treat in diseases_data:
            d = Disease(name=name, description=desc, treatment=treat)
            db.session.add(d)
            disease_objs[name] = d
        db.session.commit()

        # --- Knowledge Base Rules ---
        def add_rule(disease_name, symptom_names, weight=1.0):
            d = disease_objs[disease_name]
            r = Rule(disease=d, confidence_weight=weight)
            db.session.add(r)
            for s_name in symptom_names:
                db.session.add(RuleCondition(rule=r, symptom=symptom_objs[s_name]))

        # Head
        add_rule('Migraine', ['Severe Headache', 'Nausea', 'Sensitivity to Light'], 1.0)
        add_rule('Tension Headache', ['Dull Headache', 'Neck Stiffness'], 0.9)
        add_rule('Cluster Headache', ['Cluster Pain', 'Eye Pressure', 'Red Eyes'], 1.0)
        add_rule('Meningitis', ['Severe Headache', 'Fever', 'Neck Stiffness', 'Confusion'], 1.0)
        add_rule('Concussion', ['Dizziness', 'Confusion', 'Nausea', 'Headache' if 'Headache' in symptom_objs else 'Severe Headache'], 0.9)
        
        # Eyes
        add_rule('Allergic Conjunctivitis', ['Itchy Eyes', 'Red Eyes', 'Watery Eyes', 'Sneezing'], 1.0)
        add_rule('Dry Eye Syndrome', ['Eye Pressure', 'Blurred Vision', 'Red Eyes'], 0.8)
        add_rule('Cataract', ['Blurred Vision', 'Sensitivity to Light'], 0.7)
        add_rule('Glaucoma', ['Eye Pressure', 'Blurred Vision', 'Severe Headache'], 1.0)
        add_rule('Viral Conjunctivitis', ['Red Eyes', 'Watery Eyes', 'Fever'], 0.9)
        
        # Ears
        add_rule('Otitis Media', ['Ear Pain', 'Fever', 'Ear Fullness'], 1.0)
        add_rule('Tinnitus', ['Ringing in Ears', 'Dizziness'], 0.8)
        add_rule('Swimmer\'s Ear', ['Ear Pain', 'Fluid Discharge', 'Itchy Eyes' if 'Itchy Eyes' in symptom_objs else 'Red Eyes'], 0.9)
        add_rule('Labyrinthitis', ['Dizziness', 'Hearing Loss', 'Nausea'], 1.0)
        add_rule('Meniere\'s Disease', ['Dizziness', 'Ringing in Ears', 'Hearing Loss', 'Ear Fullness'], 1.0)
        
        # Nose/Throat
        add_rule('Common Cold', ['Runny Nose', 'Sneezing', 'Sore Throat', 'Cough'], 0.9)
        add_rule('Sinusitis', ['Pressure in Face', 'Nasal Congestion', 'Dull Headache', 'Yellow/Green Mucus'], 1.0)
        add_rule('Strep Throat', ['Sore Throat', 'Fever', 'Swollen Tonsils'], 1.0)
        add_rule('Tonsillitis', ['Sore Throat', 'Swollen Tonsils', 'Fever', 'Loss of Voice'], 0.9)
        add_rule('Laryngitis', ['Loss of Voice', 'Sore Throat', 'Cough'], 0.8)
        
        # Chest/Lungs
        add_rule('Asthma', ['Wheezing', 'Shortness of Breath', 'Chest Tightness', 'Cough'], 1.0)
        add_rule('Bronchitis', ['Cough', 'Yellow/Green Mucus', 'Fatigue', 'Chest Pain'], 0.9)
        add_rule('Pneumonia', ['Fever', 'Cough', 'Shortness of Breath', 'Chest Pain', 'Yellow/Green Mucus'], 1.0)
        add_rule('Angina', ['Chest Pain', 'Shortness of Breath', 'Chest Tightness'], 0.9)
        add_rule('Heart Attack', ['Chest Pain', 'Rapid Heartbeat', 'Shortness of Breath', 'Nausea'], 1.0)
        
        # Abdomen
        add_rule('Gastroenteritis', ['Nausea', 'Vomiting', 'Diarrhea', 'Abdominal Cramps', 'Fever'], 1.0)
        add_rule('GERD', ['Heartburn', 'Bloating', 'Nausea'], 0.9)
        add_rule('Gastritis', ['Abdominal Cramps', 'Nausea', 'Bloating'], 0.8)
        add_rule('Appendicitis', ['Lower Right Pain', 'Fever', 'Nausea', 'Vomiting'], 1.0)
        add_rule('Food Poisoning', ['Vomiting', 'Diarrhea', 'Abdominal Cramps', 'Chills'], 0.9)
        
        # Pelvic
        add_rule('UTI', ['Frequent Urination', 'Painful Urination', 'Pelvic Pain'], 1.0)
        add_rule('Kidney Stones', ['Back Pain', 'Pelvic Pain', 'Nausea', 'Painful Urination'], 1.0)
        add_rule('Cystitis', ['Frequent Urination', 'Pelvic Pain', 'Chills'], 0.8)
        add_rule('PCOS', ['Irregular Periods', 'Excess Hair Growth', 'Acne', 'Weight Gain'], 1.0)
        add_rule('Endometriosis', ['Pelvic Pain', 'Back Pain', 'Irregular Periods'], 0.9)
        
        # Systemic/Hormonal
        add_rule('COVID-19', ['Fever', 'Cough', 'Loss of Taste/Smell', 'Fatigue'], 1.0)
        add_rule('Influenza', ['Fever', 'Chills', 'Muscle Aches', 'Fatigue', 'Headache' if 'Headache' in symptom_objs else 'Dull Headache'], 1.0)
        add_rule('Hypothyroidism', ['Fatigue', 'Weight Gain', 'Cold Intolerance', 'Dry Skin', 'Constipation'], 1.0)
        add_rule('Hyperthyroidism', ['Weight Loss', 'Rapid Heartbeat', 'Heat Intolerance', 'Anxiety/Tremors'], 1.0)
        add_rule('Type 2 Diabetes', ['Excessive Thirst', 'Frequent Urination', 'Fatigue', 'Blurred Vision'], 1.0)
        add_rule('Addison\'s Disease', ['Fatigue', 'Weight Loss', 'Darkened Skin', 'Salt Craving'], 1.0)
        add_rule('Cushing\'s Syndrome', ['Moon Face', 'Weight Gain', 'Thin Skin', 'High Blood Pressure'], 1.0)

        db.session.commit()
        print("Knowledge base successfully expanded with head-to-feet organ classification!")

if __name__ == '__main__':
    seed_medical_knowledge()
