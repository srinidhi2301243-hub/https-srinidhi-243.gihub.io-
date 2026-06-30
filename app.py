# Import required modules
from flask import Flask, render_template, request, redirect
from flask_login import LoginManager, login_user
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
from flask_socketio import SocketIO, send

# Import database and User model
from models import db, User

# Create Flask app
app = Flask(__name__)
socketio = SocketIO(app)

# Secret key for security
app.config['SECRET_KEY'] = 'secretkey'

# SQLite database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chat.db'

# Initialize database
db.init_app(app)

# Login Manager
login_manager = LoginManager()
login_manager.init_app(app)

# Login Manager
login_manager = LoginManager()
login_manager.init_app(app)

# User Loader Function
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Create database tables
with app.app_context():
    db.create_all()


# Home Page
@app.route('/')
def home():
    return redirect('/login')


# Register Page
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        # Check if username already exists
        user = User.query.filter_by(username=username).first()

        if user:
            return "Username already exists"

        # Encrypt password
        hashed_password = generate_password_hash(password)

        # Create new user
        new_user = User(
            username=username,
            password=hashed_password
        )

        # Save to database
        db.session.add(new_user)
        db.session.commit()

        return redirect('/login')

    return render_template('register.html')


# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(
                user.password, password):

            login_user(user)

            return redirect('/chat')

        return "Invalid Username or Password"

    return render_template('login.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@socketio.on('message')
def handle_message(msg):
    send(msg, broadcast=True)

# Run Application
if __name__ == '__main__':
    socketio.run(app, debug=True)