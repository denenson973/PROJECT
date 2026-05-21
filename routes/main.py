import os
import uuid
from werkzeug.utils import secure_filename
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from extensions import db
from models.complaint import Complaint

main_bp = Blueprint('main', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf', 'doc', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_complaint_id():
    import random
    import string
    from datetime import datetime
    year = datetime.now().year
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"CMP-{year}-{random_str}"

@main_bp.route('/')
def index():
    total = Complaint.query.count()
    resolved = Complaint.query.filter_by(status='Resolved').count()
    pending = Complaint.query.filter_by(status='Pending').count()
    return render_template('index.html', stats={'total': total, 'resolved': resolved, 'pending': pending})

@main_bp.route('/submit', methods=['GET', 'POST'])
def submit_complaint():
    if request.method == 'POST':
        student_name = request.form.get('student_name')
        department = request.form.get('department')
        category = request.form.get('category')
        title = request.form.get('title')
        description = request.form.get('description')
        priority = request.form.get('priority')
        email = request.form.get('email')
        
        if not all([student_name, department, category, title, description, priority, email]):
            flash('All required fields must be filled.', 'danger')
            return redirect(url_for('main.submit_complaint'))
            
        file = request.files.get('attachment')
        attachment_path = None
        
        if file and file.filename != '':
            if allowed_file(file.filename):
                filename = secure_filename(file.filename)
                unique_filename = f"{uuid.uuid4().hex}_{filename}"
                file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(file_path)
                attachment_path = unique_filename
            else:
                flash('Invalid file type uploaded. Allowed: png, jpg, jpeg, pdf, doc, docx', 'danger')
                return redirect(url_for('main.submit_complaint'))
            
        complaint_id = generate_complaint_id()
        
        new_complaint = Complaint(
            complaint_id=complaint_id,
            student_name=student_name,
            department=department,
            category=category,
            title=title,
            description=description,
            priority=priority,
            email=email,
            attachment_path=attachment_path
        )
        
        db.session.add(new_complaint)
        db.session.commit()
        
        flash(f'Complaint submitted successfully! Your Tracking ID is {complaint_id}', 'success')
        return redirect(url_for('main.index'))
        
    return render_template('submit_complaint.html')

@main_bp.route('/track', methods=['GET'])
def track_complaint():
    query = request.args.get('complaint_id')
    if query:
        complaint = Complaint.query.filter_by(complaint_id=query).first()
        if complaint:
            return redirect(url_for('main.complaint_detail', id=complaint.id))
        else:
            flash('Complaint not found with the provided Tracking ID.', 'danger')
    return render_template('track_complaint.html')

@main_bp.route('/complaint/<int:id>')
def complaint_detail(id):
    complaint = Complaint.query.get_or_404(id)
    return render_template('complaint_detail.html', complaint=complaint)
