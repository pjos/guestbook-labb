from flask import Flask, request, redirect
from flask.templating import render_template
from flask_sqlalchemy import SQLAlchemy
import html

app = Flask(__name__)
app.debug = True
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Avoids a warning

db = SQLAlchemy(app)



# Model
class Entry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    message = db.Column(db.String(500), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f"{self.name},{self.message},{self.created_at}"

# function to render index page
@app.route('/')
def index():
    entries = Entry.query.order_by(Entry.created_at.desc()).all()
    return render_template('index.html', entries=entries)

# /entries enligt specifikation
@app.route('/entries', methods=["POST"])
def entry():
    name = request.form.get("name")
    message = request.form.get("message")

    # Validering av formulärdata enligt specifikation
    if name != '' and message != '' and len(name) <= 50 and len(message) <= 500:
        p = Entry(name=name, message=message)
        db.session.add(p)
        db.session.commit()
        return redirect('/')
    else:
        return redirect('/')

@app.route('/delete/<int:id>')
def erase(id): 
    data = Entry.query.get(id)
    db.session.delete(data)
    db.session.commit()
    return redirect('/')

from datetime import datetime
@app.template_filter('pretty_date')
def pretty_date(value, fmt='%Y-%m-%d'):
    try:
        return value.date()
    except Exception:
        return value

if __name__ == '__main__':
    with app.app_context():  # Needed for DB operations outside a request
        db.create_all()      # Creates the database and tables
    app.run(host='0.0.0.0')
    