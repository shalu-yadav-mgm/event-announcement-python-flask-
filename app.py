from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from functools import wraps
import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = datetime.timedelta(minutes=30)

db = SQLAlchemy(app)

# --- Database Models ---

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    date = db.Column(db.String(20), nullable=False)
    time = db.Column(db.String(20), nullable=False)
    registrations = db.relationship('Registration', backref='event', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"Event('{self.title}', '{self.date}')"

class Registration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    branch = db.Column(db.String(50), nullable=False)
    batch = db.Column(db.String(20), nullable=False)
    
    __table_args__ = (db.UniqueConstraint('event_id', 'email', name='_event_email_uc'),)

    def __repr__(self):
        return f"Registration('{self.name}', '{self.email}')"

# --- Admin Authentication ---
ADMIN_USERNAME = "admin@gmail.com"
ADMIN_PASSWORD = "admin@123" # In a real app, use hashed passwords!

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# --- Frontend Routes ---

@app.route('/')
def index():
    events = Event.query.order_by(Event.date).all()
    return render_template('index.html', events=events)

@app.route('/register/<int:event_id>', methods=['GET'])
def register(event_id):
    event = Event.query.get_or_404(event_id)    
    return render_template('register.html', event=event)

@app.route('/register-event/', methods=['POST'])
def submit_registration(): 
       
    if request.method == 'POST':
        
        name = request.form['name']
        
        email = request.form['email']
        branch = request.form['branch']
        batch = request.form['batch']
        event_id= request.form['event_id']

        event = Event.query.get_or_404(event_id)

        existing_registration = Registration.query.filter_by(event_id=event_id, email=email).first()
        if existing_registration:
            flash('You have already registered for this event with this email address.', 'warning')
            return redirect(url_for('register', event_id=event_id))

        new_registration = Registration(
            event_id=event.id,
            name=name,
            email=email,
            branch=branch,
            batch=batch
        )
        try:
            db.session.add(new_registration)
            db.session.commit()
            flash(f'Successfully registered for {event.title}!', 'success')
            return redirect(url_for('index'))
        except:
            db.session.rollback()
            flash('An error occurred. Please try again.', 'danger')


# --- Admin Routes ---

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin_logged_in'):
        return redirect(url_for('admin_dashboard'))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            session.permanent = True 
            flash('Login successful!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'danger')
    return render_template('admin_login.html')


@app.route('/project-report')
def project_report():
    """Render the project report / synopsis page."""
    return render_template('project_report.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin_login'))
@app.route('/delete-event2/<int:eid>')
def delete_event2(eid):
    event = Event.query.get_or_404(eid)
    db.session.delete(event)
    db.session.commit()
    return f" deleted{eid}"

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    events = Event.query.order_by(Event.date).all()
    return render_template('admin_dashboard.html', events=events)



    
    
    # Convert date and time to a more standard format if needed
    try:
        date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
        time_obj = datetime.datetime.strptime(time_str, '%H:%M').time()
        
        # Formatting for display
        formatted_date = date_obj.strftime('%B %d, %Y')
        formatted_time = time_obj.strftime('%I:%M %p')

        new_event = Event(
            title=title, 
            description=description, 
            date=formatted_date, 
            time=formatted_time
        )
        db.session.add(new_event)
        db.session.commit()
        flash('Event created successfully!', 'success')
    except ValueError:
        flash('Invalid date or time format. Please use YYYY-MM-DD and HH:MM.', 'danger')
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred: {e}', 'danger')
        
    return redirect(url_for('admin_dashboard'))


@app.route('/admin/event/<int:event_id>')
@login_required
def admin_event_details(event_id):
    event = Event.query.get_or_404(event_id)
    return render_template('admin_event_details.html', event=event, registrations=event.registrations)

@app.route('/admin/event/delete/<int:event_id>', methods=['DELETE'])
@login_required
def delete_event(event_id):
    event = Event.query.get_or_404(event_id)
    try:
        db.session.delete(event)
        db.session.commit()
        flash(f'Event "{event.title}" and all its registrations have been deleted.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'An error occurred while deleting the event: {e}', 'danger')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
