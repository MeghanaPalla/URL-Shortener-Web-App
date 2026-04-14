from flask import render_template, flash, redirect, url_for
from app import app,db
from app.models import URL
from app.encoder import encode_base64
from app.forms import URLShortenerForm

@app.route('/',methods = ['GET', 'POST'])
@app.route('/index', methods=['GET','POST'])
def index():
    form = URLShortenerForm()  # Create an instance of the form to handle user input
    short_url = None # Initialize short_url to None, it will be set after form submission

    if form.validate_on_submit(): #is it valid and submitted?
        long_url = form.long_url.data

        # save long URL first
        url = URL(long_url=long_url, short_url='temp')
        db.session.add(url)
        db.session.commit()   # id is generated here after commit

        # base64 short code from ID
        url.short_url = encode_base64(url.id)
        db.session.commit()

        short_url = url.short_url

    return render_template('index.html', form=form, short_url=short_url)

@app.route('/<short_url>')
def redirect_short_url(short_url):
    url = db.session.scalar(db.select(URL).where(URL.short_url == short_url))
    if url:
        return redirect(url.long_url)
    else:
        flash('Short URL not found')
        return redirect(url_for('index'))
