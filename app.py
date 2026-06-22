from flask import Flask, render_template, request
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail,Message

app = Flask(__name__)
app.config.update(
    MAIL_SERVER='smtp.gmail.com',
    MAIL_PORT=465,
    MAIL_USE_SSL=True,
    MAIL_USERNAME='tracknfix7@gmail.com',
    MAIL_PASSWORD='nqteenlhqxgenqyt'
)
mail=Mail(app)
# DATABASE CONNECTION
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Hetm189@localhost/contact'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# DATABASE MODEL
class Contact(db.Model):
    __tablename__ = 'contact'

    srno = db.Column(db.Integer, primary_key=True)
    name_of_person = db.Column(db.Text, nullable=False)
    email = db.Column(db.String(50), nullable=False)
    contact = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    date_of_contact = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


# CREATE TABLES
with app.app_context():
    db.create_all()


# LOGIN PAGE
@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if username == 'Het' and password == '1234':
            return render_template('home.html', username=username)

        else:
            return "Invalid User"

    return render_template('login.html')


# HOME PAGE
@app.route('/home')
def home():
    return render_template('home.html')


# ABOUT PAGE
@app.route('/about')
def about():
    return render_template('about.html')


# CONTACT PAGE
@app.route('/contact', methods=['GET', 'POST'])
def contact():

    if request.method == 'POST':

        name = request.form.get('name_of_person')
        email = request.form.get('email')
        phone = request.form.get('contact')
        message = request.form.get('message')

        # CREATE OBJECT
        entry = Contact(
            name_of_person=name,
            email=email,
            contact=phone,
            message=message
        )

        # SAVE TO DATABASE
        db.session.add(entry)
        db.session.commit()
        mail.send_message(
            'New Message Send By '+name,
            sender=email,
            recipients=['tracknfix7@gmail.com'],
            body="Message: "+message+"\n"+"Name: "+name+"\n"+"Phone Number: "+phone+"\n"+"Email: "+email
        )

        return "Message Sent Successfully"

    return render_template('contact.html')

@app.route('/logout')
def logout():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)