from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# --- App Setup ---
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# -----------------------------------------------
# Database Models
# -----------------------------------------------

class Organizer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20))
    events = db.relationship('Event', backref='organizer', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone or '',
            'event_count': len(self.events)
        }


class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    organizer_id = db.Column(db.Integer, db.ForeignKey('organizer.id'), nullable=False)
    attendees = db.relationship('Attendee', backref='event', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'date': self.date,
            'location': self.location,
            'organizer_id': self.organizer_id,
            'organizer_name': self.organizer.name if self.organizer else '',
            'attendee_count': len(self.attendees)
        }


class Attendee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'event_id': self.event_id,
            'event_title': self.event.title if self.event else ''
        }


# -----------------------------------------------
# Page Route
# -----------------------------------------------

@app.route('/')
def index():
    return render_template('index.html')


# -----------------------------------------------
# Organizer Routes
# -----------------------------------------------

@app.route('/organizers', methods=['GET'])
def get_organizers():
    organizers = Organizer.query.all()
    return jsonify([o.to_dict() for o in organizers])

@app.route('/organizers', methods=['POST'])
def add_organizer():
    data = request.json
    if not data.get('name') or not data.get('email'):
        return jsonify({'error': 'Name and email are required'}), 400
    o = Organizer(name=data['name'], email=data['email'], phone=data.get('phone', ''))
    db.session.add(o)
    db.session.commit()
    return jsonify(o.to_dict()), 201

@app.route('/organizers/<int:id>', methods=['PUT'])
def update_organizer(id):
    o = Organizer.query.get_or_404(id)
    data = request.json
    o.name = data.get('name', o.name)
    o.email = data.get('email', o.email)
    o.phone = data.get('phone', o.phone)
    db.session.commit()
    return jsonify(o.to_dict())

@app.route('/organizers/<int:id>', methods=['DELETE'])
def delete_organizer(id):
    o = Organizer.query.get_or_404(id)
    db.session.delete(o)
    db.session.commit()
    return jsonify({'message': 'Deleted'})


# -----------------------------------------------
# Event Routes
# -----------------------------------------------

@app.route('/events', methods=['GET'])
def get_events():
    events = Event.query.all()
    return jsonify([e.to_dict() for e in events])

@app.route('/events', methods=['POST'])
def add_event():
    data = request.json
    if not data.get('title') or not data.get('date') or not data.get('location') or not data.get('organizer_id'):
        return jsonify({'error': 'Title, date, location and organizer are required'}), 400
    e = Event(title=data['title'], date=data['date'], location=data['location'], organizer_id=data['organizer_id'])
    db.session.add(e)
    db.session.commit()
    return jsonify(e.to_dict()), 201

@app.route('/events/<int:id>', methods=['PUT'])
def update_event(id):
    e = Event.query.get_or_404(id)
    data = request.json
    e.title = data.get('title', e.title)
    e.date = data.get('date', e.date)
    e.location = data.get('location', e.location)
    e.organizer_id = data.get('organizer_id', e.organizer_id)
    db.session.commit()
    return jsonify(e.to_dict())

@app.route('/events/<int:id>', methods=['DELETE'])
def delete_event(id):
    e = Event.query.get_or_404(id)
    db.session.delete(e)
    db.session.commit()
    return jsonify({'message': 'Deleted'})


# -----------------------------------------------
# Attendee Routes
# -----------------------------------------------

@app.route('/attendees', methods=['GET'])
def get_attendees():
    attendees = Attendee.query.all()
    return jsonify([a.to_dict() for a in attendees])

@app.route('/attendees', methods=['POST'])
def add_attendee():
    data = request.json
    if not data.get('name') or not data.get('email') or not data.get('event_id'):
        return jsonify({'error': 'Name, email and event are required'}), 400
    a = Attendee(name=data['name'], email=data['email'], event_id=data['event_id'])
    db.session.add(a)
    db.session.commit()
    return jsonify(a.to_dict()), 201

@app.route('/attendees/<int:id>', methods=['PUT'])
def update_attendee(id):
    a = Attendee.query.get_or_404(id)
    data = request.json
    a.name = data.get('name', a.name)
    a.email = data.get('email', a.email)
    a.event_id = data.get('event_id', a.event_id)
    db.session.commit()
    return jsonify(a.to_dict())

@app.route('/attendees/<int:id>', methods=['DELETE'])
def delete_attendee(id):
    a = Attendee.query.get_or_404(id)
    db.session.delete(a)
    db.session.commit()
    return jsonify({'message': 'Deleted'})


# -----------------------------------------------
# Run the App
# -----------------------------------------------

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database ready!")
    print("Running at http://localhost:5000")
    app.run(debug=True)
