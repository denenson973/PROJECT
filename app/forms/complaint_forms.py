from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length

class ComplaintForm(FlaskForm):
    category = SelectField('Category', choices=[
        ('Infrastructure', 'Infrastructure'),
        ('Academic', 'Academic'),
        ('Hostel', 'Hostel'),
        ('IT Support', 'IT Support'),
        ('Other', 'Other')
    ], validators=[DataRequired()])
    title = StringField('Title', validators=[DataRequired(), Length(min=5, max=150)])
    description = TextAreaField('Description', validators=[DataRequired(), Length(min=10)])
    priority = SelectField('Priority', choices=[
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High')
    ], validators=[DataRequired()])
    attachment = FileField('Attachment (Optional)', validators=[
        FileAllowed(['jpg', 'png', 'jpeg', 'pdf'], 'Images and PDFs only!')
    ])
    submit = SubmitField('Submit Complaint')
