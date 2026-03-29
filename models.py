from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

# Association table for Consultation and Symptoms (many-to-many)
consultation_symptoms = db.Table('consultation_symptoms',
    db.Column('consultation_id', db.Integer, db.ForeignKey('consultation.id'), primary_key=True),
    db.Column('symptom_id', db.Integer, db.ForeignKey('symptom.id'), primary_key=True)
)

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default='Patient')  # Admin, Doctor, Patient

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Symptom(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), default='General')  # Head, Eyes, Ears, Nose/Throat, Chest, Lungs, Abdomen, Pelvic, Limbs/Skin, Systemic
    description = db.Column(db.String(255))
    
    def __repr__(self):
        return f'<Symptom {self.name}>'

class Disease(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text)
    treatment = db.Column(db.Text)
    
    rules = db.relationship('Rule', backref='disease', lazy=True, cascade="all, delete-orphan")
    diagnoses = db.relationship('Diagnosis', backref='disease', lazy=True)

class Rule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    disease_id = db.Column(db.Integer, db.ForeignKey('disease.id'), nullable=False)
    confidence_weight = db.Column(db.Float, default=1.0) # How much this set of symptoms indicates this disease
    
    conditions = db.relationship('RuleCondition', backref='rule', lazy=True, cascade="all, delete-orphan")

class RuleCondition(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    rule_id = db.Column(db.Integer, db.ForeignKey('rule.id'), nullable=False)
    symptom_id = db.Column(db.Integer, db.ForeignKey('symptom.id'), nullable=False)
    
    symptom = db.relationship('Symptom', backref='rule_conditions')

class Consultation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    symptoms = db.relationship('Symptom', secondary=consultation_symptoms, backref=db.backref('consultations', lazy='dynamic'))
    diagnoses = db.relationship('Diagnosis', backref='consultation', lazy=True, cascade="all, delete-orphan")

class Diagnosis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    consultation_id = db.Column(db.Integer, db.ForeignKey('consultation.id'), nullable=False)
    disease_id = db.Column(db.Integer, db.ForeignKey('disease.id'), nullable=False)
    confidence_score = db.Column(db.Float)
    explanation = db.Column(db.Text)
