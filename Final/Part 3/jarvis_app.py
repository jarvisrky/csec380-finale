##### FINAL - Part 3 #####
##### CSEC-380/480 - Dylan Jarvis ####

'''
3) Flask registration app from Part 2 that saves valid registrations to Postgres.
'''

from flask import Flask, render_template, request, redirect, url_for
import re
import logging
import psycopg2


app = Flask(__name__)
logging.basicConfig(filename='web_log.log', level=logging.DEBUG, format='%(asctime)s | %(levelname)s | %(message)s')


def save_user(firstname, lastname, phone, email, department):
    db_hotline = psycopg2.connect(host='127.0.0.1', port=5432, dbname='flask_db', user='djarvis3', password='csec380480')
    with db_hotline, db_hotline.cursor() as scribe:
        scribe.execute(
            'INSERT INTO users (first_name, last_name, phone_number, email_address, department) VALUES (%s, %s, %s, %s, %s)',
            (firstname, lastname, phone, email, department))
    db_hotline.close()


@app.route('/')
def index():
    fields = {
        'first_name': {
            'name': 'firstname',
            'description': 'First Name:',
            'placeholder': 'Enter your first name'
        },
        'last_name': {
            'name': 'lastname',
            'description': 'Last Name:',
            'placeholder': 'Enter your last name'
        },
        'phone': {
            'name': 'phone',
            'description': 'Phone Number:',
            'placeholder': 'Enter your phone number'
        },
        'email': {
            'name': 'email',
            'description': 'Email Address:',
            'placeholder': 'Enter your email address'
        },
    }

    departments = [
        {'id': 'HR', 'name': 'Human Resources'},
        {'id': 'IT', 'name': 'Information Technology'},
        {'id': 'Finance', 'name': 'Finance'},
        {'id': 'Marketing', 'name': 'Marketing'},
        {'id': 'Sales', 'name': 'Sales'}
    ]

    logging.debug('Rendering Template...')
    return render_template('register.j2', fields=fields, departments=departments)


@app.route('/register', methods=['POST'])
def register():
    firstname = request.form['firstname'].strip()
    lastname = request.form['lastname'].strip()
    phone = request.form['phone'].strip()
    email = request.form['email'].strip()
    department = request.form['department'].strip()

    whole_enchilada = f'First Name: {firstname}, Last Name: {lastname}, Phone: {phone}, Email: {email}, Department: {department}'
    logging.debug(f'Form Data | {whole_enchilada}')

    email_regex = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
    if not re.fullmatch(email_regex, email):
        logging.error(f'Email Regex did not match. Email Given: {email}')
        return redirect(url_for('error', message='Invalid email format. Please enter a valid email (e.g., user@domain.com).'))

    phone_regex = r'(\(\d{3}\) ?|\d{3}[-. ]?)\d{3}[-. ]?\d{4}'
    if not re.fullmatch(phone_regex, phone):
        logging.error(f'Phone Regex did not match. Phone Given: {phone}')
        return redirect(url_for('error', message='Invalid phone number. Please enter a valid phone number.'))

    save_user(firstname, lastname, phone, email, department)
    logging.info(f'User Registered! | {whole_enchilada}')
    return redirect(url_for('index'))


@app.route('/error')
def error():
    oopsie = request.args.get('message', 'Something went sideways.')
    logging.info('Error template rendered')
    return render_template('error.j2', oopsie=oopsie)


if __name__ == '__main__':
    logging.info('Webserver is running on http://127.0.0.1:5000')
    app.run(debug=True)
