

import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
db_path = os.path.join(os.path.dirname(__file__), 'site.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Predefined database table model
class UserContact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False)

# 1. Home Route
@app.route('/')
def home():
    latest_contact = UserContact.query.order_by(UserContact.id.desc()).first()
    return render_template('home.html', contact=latest_contact)

# 2. About Route
@app.route('/about')
def about():
    return render_template('about.html')

# 3. Contact Route (Handles Form)
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        user_email = request.form.get('email')
        user_phone = request.form.get('phone')
        
        new_contact = UserContact(email=user_email, phone=user_phone)
        db.session.add(new_contact)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('contact.html')

# 4. Products Route (THIS IS WHAT WAS MISSING!)



@app.route('/products')
def products():
    all_products = [
        {
            "name": "Laptop Pro 15",
            "price": "$999.00",
            "description": "High performance laptop with 16GB RAM and 512GB SSD storage."
        },
        {
            "name": "Wireless Headphones",
            "price": "$149.99",
            "description": "Noise-canceling over-ear headphones with 30 hours of battery life."
        },
        {
            "name": "Smart Watch Series 5",
            "price": "$249.50",
            "description": "Track your daily fitness, heart rate, and receive notifications instantly."
        }
    ]
    return render_template('products.html', products=all_products)





if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
