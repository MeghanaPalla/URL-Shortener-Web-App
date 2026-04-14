from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length,URL

class URLShortenerForm(FlaskForm):
    long_url = StringField('Enter URL', validators=[DataRequired(message="Please enter a URL"), URL(message="Enter a valid URL"), Length(max=500)])
    submit = SubmitField('Shorten') # Submit button to trigger the form submission