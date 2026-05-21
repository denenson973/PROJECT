from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.admin import bp
from app.models.complaint import Complaint
from app.models.user import User
from app.forms.admin_forms import UpdateComplaintForm
from app.utils.decorators import admin_required

@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_users = User.query.filter_by(role='student').count()
    total_complaints = Complaint.query.count()
    resolved = Complaint.query.filter_by(status='Resolved').count()
    pending = Complaint.query.filter_by(status='Pending').count()
    recent_complaints = Complaint.query.order_by(Complaint.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', title='Admin Dashboard',
                           total_users=total_users, total_complaints=total_complaints,
                           resolved=resolved, pending=pending, recent_complaints=recent_complaints)

@bp.route('/complaints')
@login_required
@admin_required
def complaint_management():
    page = request.args.get('page', 1, type=int)
    complaints = Complaint.query.order_by(Complaint.created_at.desc()).paginate(page=page, per_page=10)
    return render_template('admin/complaint_management.html', title='Manage Complaints', complaints=complaints)

@bp.route('/complaint/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def update_complaint(id):
    complaint = Complaint.query.get_or_404(id)
    form = UpdateComplaintForm()
    if form.validate_on_submit():
        complaint.status = form.status.data
        complaint.priority = form.priority.data
        complaint.admin_remark = form.admin_remark.data
        db.session.commit()
        flash('Complaint has been updated.', 'success')
        return redirect(url_for('admin.complaint_management'))
    elif request.method == 'GET':
        form.status.data = complaint.status
        form.priority.data = complaint.priority
        form.admin_remark.data = complaint.admin_remark
    return render_template('admin/update_complaint.html', title='Update Complaint', form=form, complaint=complaint)

@bp.route('/users')
@login_required
@admin_required
def user_management():
    page = request.args.get('page', 1, type=int)
    users = User.query.filter_by(role='student').order_by(User.created_at.desc()).paginate(page=page, per_page=10)
    return render_template('admin/user_management.html', title='Manage Users', users=users)
