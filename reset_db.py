from app import create_app, db
from app.models.user import User

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()
    
    # Create admin if it doesn't exist
    admin = User.query.filter_by(email='admin@sccm.com').first()
    if not admin:
        admin = User(
            full_name='System Administrator',
            department='Administration',
            email='admin@sccm.com',
            role='admin'
        )
        admin.set_password('Admin@123')
        db.session.add(admin)
        db.session.commit()
        print("Database reset successfully. Admin user created: admin@sccm.com / Admin@123")
    else:
        print("Admin user already exists.")
