##### FINAL - CSEC-380/480 - Dylan Jarvis ####

''' 2) 10 Points: Flask/Jinja/Regex/Logging. See PDF for Instructions. '''

from flask 
import Flask, render_template, request, redirect, url_for
import re
import logging


# Startup
app = Flask(__name__)

logging.basicConfig(
    filename='web_log.log',
    level=logging.DEBUG,
    format='%(asctime)s | %(levelname)s | %(message)s'
)

#logging.getLogger('watchdog').setLevel(logging.WARNING) optional if error output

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


# Add form data
@app.route('/register', methods=['POST'])
def register():
    firstname = request.form.get('firstname', '').strip()
    lastname = request.form.get('lastname', '').strip()
    phone = request.form.get('phone', '').strip()
    email = request.form.get('email', '').strip()
    department = request.form.get('department', '').strip()

    user_info = (f'First Name: {firstname}, Last Name: {lastname}, Phone: {phone}, '
                 f'Email: {email}, Department: {department}')

    # debug ouptput
    logging.debug(f'Form Data | {user_info}')
    # Email params
    email_regex = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    # Validate Email. If validation fails, call the error function and include an error message.
    # Logging error message that states the incorrect email.
    if not re.match(email_regex, email):
        logging.error(f'Email Regex did not match. Email Given: {email}')
        return redirect(url_for('error', message='Invalid email format. Please enter a valid email (e.g., user@domain.com).'))

    # phone params, optional formats 8168675309, 816-867-5309, (816) 867-5309, 816.867.5309
    phone_regex = r'^\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$'

    # Validate number. If can't validate, calls the error function and includes output
    # Logging error message that states the incorrect phone number.
    if not re.match(phone_regex, phone):
        logging.error(f'Phone Regex did not match. Phone Given: {phone}')
        return redirect(url_for('error', message='Invalid phone number. Please enter a valid phone number.'))
    # If all inputs are valid, redirect to base
    logging.info(f'User Registered! | {user_info}')
    return redirect(url_for('index'))


# Add Flask route that displays an error if unformatted input
@app.route('/error')
def error():
    # Get error URL parameter
    message = request.args.get('message', 'An unknown error occurred.')
    # Logging info message stating the error template has been rendered
    logging.info('Error template rendered')
    # Render error HTML code that displays error message from parameter
    return render_template('error.j2', message=message)
    

# @localhost:5000
if __name__ == '__main__':
    logging.info('Webserver is running on http://127.0.0.1:5000')
    app.run(debug=True)
