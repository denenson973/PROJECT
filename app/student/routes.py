from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.student import bp
from app.models.complaint import Complaint
from app.forms.complaint_forms import ComplaintForm
from app.utils.decorators import student_required
from app.utils.security import save_file

@bp.route('/dashboard')
@login_required
@student_required
def dashboard():
    complaints = current_user.complaints.order_by(Complaint.created_at.desc()).limit(5).all()
    total = current_user.complaints.count()
    resolved = current_user.complaints.filter_by(status='Resolved').count()
    pending = current_user.complaints.filter_by(status='Pending').count()
    return render_template('student/dashboard.html', title='Student Dashboard',
                           complaints=complaints, total=total, resolved=resolved, pending=pending)

@bp.route('/submit-complaint', methods=['GET', 'POST'])
@login_required
@student_required
def submit_complaint():
    form = ComplaintForm()
    if form.validate_on_submit():
        attachment_filename = None
        if form.attachment.data:
            attachment_filename = save_file(form.attachment.data)
        
        complaint = Complaint(
            author=current_user,
            category=form.category.data,
            title=form.title.data,
            description=form.description.data,
            priority=form.priority.data,
            attachment_path=attachment_filename
        )
        db.session.add(complaint)
        db.session.commit()
        flash('Your complaint has been submitted successfully.', 'success')
        return redirect(url_for('student.dashboard'))
    return render_template('student/submit_complaint.html', title='Submit Complaint', form=form)

@bp.route('/history')
@login_required
@student_required
def complaint_history():
    page = request.args.get('page', 1, type=int)
    complaints = current_user.complaints.order_by(Complaint.created_at.desc()).paginate(page=page, per_page=10)
    return render_template('student/complaint_history.html', title='Complaint History', complaints=complaints)

@bp.route('/complaint/<int:id>')
@login_required
@student_required
def complaint_detail(id):
    complaint = Complaint.query.get_or_404(id)
    if complaint.author != current_user:
        flash('You do not have permission to view this complaint.', 'danger')
        return redirect(url_for('student.dashboard'))
    return render_template('student/complaint_detail.html', title='Complaint Detail', complaint=complaint)
