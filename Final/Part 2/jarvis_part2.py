##### FINAL - Part 2 #####
##### CSEC-380/480 - Dylan Jarvis ####

'''
2) 10 Points: Flask/Jinja/Regex/Logging. See PDF for Instructions.
'''

from flask import Flask, render_template, request, redirect, url_for
import re
import logging


# Instantiate Flask app and setup logging
app = Flask(__name__)

logging.basicConfig(
    filename='web_log.log',
    level=logging.DEBUG,
    format='%(asctime)s | %(levelname)s | %(message)s'
)
# If the 'watchdog' package is installed, Flask's debug reloader uses it and it floods the
# log with DEBUG file-change events (including writes to web_log.log itself). Quiet it.
logging.getLogger('watchdog').setLevel(logging.WARNING)

# Add Flask route that targets the root directory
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

    # Logging debug message that states the template is being rendered
    logging.debug('Rendering Template...')

    # Render Jinja template
    return render_template('register.j2', fields=fields, departments=departments)


# Add Flask route that lets user post form data
@app.route('/register', methods=['POST'])
def register():
    # Get form data
    firstname = request.form.get('firstname', '').strip()
    lastname = request.form.get('lastname', '').strip()
    phone = request.form.get('phone', '').strip()
    email = request.form.get('email', '').strip()
    department = request.form.get('department', '').strip()

    user_info = (f'First Name: {firstname}, Last Name: {lastname}, Phone: {phone}, '
                 f'Email: {email}, Department: {department}')

    # Logging debug message that displays the collected form data
    logging.debug(f'Form Data | {user_info}')

    # Define email regex
    email_regex = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    # Validate Email. If validation fails, call the error function and include an error message.
    # Logging error message that states the incorrect email.
    if not re.match(email_regex, email):
        logging.error(f'Email Regex did not match. Email Given: {email}')
        return redirect(url_for('error', message='Invalid email format. Please enter a valid email (e.g., user@domain.com).'))

    # Define phone regex (10 digits, optionally formatted: 3125550231, 312-555-0231, (312) 555-0231, 312.555.0231)
    phone_regex = r'^\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$'

    # Validate Phone. If validation fails, call the error function and include an error message.
    # Logging error message that states the incorrect phone number.
    if not re.match(phone_regex, phone):
        logging.error(f'Phone Regex did not match. Phone Given: {phone}')
        return redirect(url_for('error', message='Invalid phone number. Please enter a valid phone number.'))

    # If all inputs are valid, redirect to root/index
    # Logging info message that states the user is registered successfully. (This is instead of performing a registration action)
    logging.info(f'User Registered! | {user_info}')
    return redirect(url_for('index'))


# Add a Flask route that displays an error if incorrect format is submitted
@app.route('/error')
def error():
    # Get error message from URL parameter
    message = request.args.get('message', 'An unknown error occurred.')
    # Logging info message stating the error template has been rendered
    logging.info('Error template rendered')
    # Render error HTML code that displays error message from parameter
    return render_template('error.j2', message=message)

if __name__ == '__main__':
    # Run webserver
    # Logging info message that states the webserver is running
    logging.info('Webserver is running on http://127.0.0.1:5000')
    app.run(debug=True)
