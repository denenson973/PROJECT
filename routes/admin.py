from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models.complaint import Complaint
from sqlalchemy import func

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
def dashboard():
    total_complaints = Complaint.query.count()
    pending_complaints = Complaint.query.filter_by(status='Pending').count()
    in_progress = Complaint.query.filter_by(status='In Progress').count()
    resolved_complaints = Complaint.query.filter_by(status='Resolved').count()
    high_priority = Complaint.query.filter_by(priority='High').count()
    
    recent_complaints = Complaint.query.order_by(Complaint.created_at.desc()).limit(5).all()
    
    category_counts = db.session.query(Complaint.category, func.count(Complaint.id)).group_by(Complaint.category).all()
    categories = [c[0] for c in category_counts]
    cat_data = [c[1] for c in category_counts]
    
    status_counts = db.session.query(Complaint.status, func.count(Complaint.id)).group_by(Complaint.status).all()
    statuses = [s[0] for s in status_counts]
    stat_data = [s[1] for s in status_counts]

    stats = {
        'total': total_complaints,
        'pending': pending_complaints,
        'in_progress': in_progress,
        'resolved': resolved_complaints,
        'high_priority': high_priority
    }
    
    chart_data = {
        'categories': categories,
        'cat_data': cat_data,
        'statuses': statuses,
        'stat_data': stat_data
    }
    
    return render_template('dashboard.html', stats=stats, recent_complaints=recent_complaints, chart_data=chart_data)

@admin_bp.route('/complaints')
def list_complaints():
    status_filter = request.args.get('status')
    category_filter = request.args.get('category')
    search = request.args.get('search')
    
    query = Complaint.query
    
    if status_filter:
        query = query.filter_by(status=status_filter)
    if category_filter:
        query = query.filter_by(category=category_filter)
    if search:
        query = query.filter(Complaint.complaint_id.ilike(f'%{search}%') | Complaint.title.ilike(f'%{search}%') | Complaint.student_name.ilike(f'%{search}%'))
        
    page = request.args.get('page', 1, type=int)
    pagination = db.paginate(query.order_by(Complaint.created_at.desc()), page=page, per_page=10, error_out=False)
    
    return render_template('complaints.html', pagination=pagination)

@admin_bp.route('/complaint/<int:id>/update', methods=['POST'])
def update_complaint(id):
    complaint = Complaint.query.get_or_404(id)
    
    status = request.form.get('status')
    admin_remark = request.form.get('admin_remark')
    
    if status:
        complaint.status = status
    if admin_remark:
        complaint.admin_remark = admin_remark
        
    db.session.commit()
    flash(f'Complaint {complaint.complaint_id} updated successfully!', 'success')
    return redirect(url_for('main.complaint_detail', id=complaint.id))
