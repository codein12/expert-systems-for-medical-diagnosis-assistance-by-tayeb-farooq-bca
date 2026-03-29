import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Symptom, Disease, Rule, RuleCondition, Consultation, Diagnosis
from inference import InferenceEngine
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = 'medical-expert-system-secret-key-123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expert_system.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Admin decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'Admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# --- Routes ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('index'))
        flash('Invalid username or password', 'danger')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role', 'Patient')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'danger')
            return redirect(url_for('register'))
        
        user = User(username=username, email=email, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful!', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/diagnose', methods=['GET', 'POST'])
@login_required
def diagnose():
    if request.method == 'POST':
        symptom_ids = [int(sid) for sid in request.form.getlist('symptoms')]
        if not symptom_ids:
            flash('Please select at least one symptom.', 'warning')
            return redirect(url_for('diagnose'))
        
        # Create consultation
        consultation = Consultation(user_id=current_user.id)
        selected_symptoms = Symptom.query.filter(Symptom.id.in_(symptom_ids)).all()
        consultation.symptoms = selected_symptoms
        db.session.add(consultation)
        
        # Run inference
        engine = InferenceEngine(symptom_ids)
        results = engine.run()
        
        # Save results to diagnosis table
        for res in results:
            diag = Diagnosis(
                consultation=consultation,
                disease_id=res['disease'].id,
                confidence_score=res['score'],
                explanation=res['explanation']
            )
            db.session.add(diag)
        
        db.session.commit()
        return redirect(url_for('results', consultation_id=consultation.id))
    
    symptoms = Symptom.query.all()
    return render_template('diagnose.html', symptoms=symptoms)

@app.route('/results/<int:consultation_id>')
@login_required
def results(consultation_id):
    consultation = Consultation.query.get_or_404(consultation_id)
    if consultation.user_id != current_user.id and current_user.role != 'Admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('index'))
    
    # Sort results by confidence score
    diagnoses = sorted(consultation.diagnoses, key=lambda x: x.confidence_score, reverse=True)
    return render_template('results.html', consultation=consultation, diagnoses=diagnoses)

@app.route('/history')
@login_required
def history():
    consultations = Consultation.query.filter_by(user_id=current_user.id).order_by(Consultation.timestamp.desc()).all()
    return render_template('history.html', consultations=consultations)

# --- Admin Routes ---

@app.route('/admin')
@login_required
@admin_required
def admin_panel():
    symptoms = Symptom.query.all()
    diseases = Disease.query.all()
    rules = Rule.query.all()
    return render_template('admin/admin.html', symptoms=symptoms, diseases=diseases, rules=rules)

@app.route('/admin/add_symptom', methods=['POST'])
@login_required
@admin_required
def add_symptom():
    name = request.form.get('name')
    description = request.form.get('description')
    if name:
        symptom = Symptom(name=name, description=description)
        db.session.add(symptom)
        db.session.commit()
        flash('Symptom added!', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/add_disease', methods=['POST'])
@login_required
@admin_required
def add_disease():
    name = request.form.get('name')
    description = request.form.get('description')
    treatment = request.form.get('treatment')
    if name:
        disease = Disease(name=name, description=description, treatment=treatment)
        db.session.add(disease)
        db.session.commit()
        flash('Disease added!', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/add_rule', methods=['POST'])
@login_required
@admin_required
def add_rule():
    disease_id = request.form.get('disease_id')
    symptom_ids = request.form.getlist('symptom_ids')
    weight = float(request.form.get('weight', 1.0))
    
    if disease_id and symptom_ids:
        rule = Rule(disease_id=disease_id, confidence_weight=weight)
        db.session.add(rule)
        for s_id in symptom_ids:
            condition = RuleCondition(rule=rule, symptom_id=s_id)
            db.session.add(condition)
        db.session.commit()
        flash('Rule added!', 'success')
    return redirect(url_for('admin_panel'))

# --- DB Initialization ---

@app.cli.command("init-db")
def init_db():
    """Clear existing data and create new tables."""
    db.drop_all()
    db.create_all()
    
    # Create Admin User
    admin = User(username='admin', email='admin@example.com', role='Admin')
    admin.set_password('admin123')
    db.session.add(admin)
    db.session.commit()
    
    # Use the comprehensive seed data
    from seed_data import seed_medical_knowledge
    seed_medical_knowledge()
    print("Database fully initialized with expert knowledge base!")

if __name__ == '__main__':
    app.run(debug=True)
