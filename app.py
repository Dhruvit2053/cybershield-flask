import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, send_file
from werkzeug.utils import secure_filename
import pandas as pd
from datetime import datetime

# Assuming sentiment.py and database.py are in the same directory
from database import init_db, add_report, get_reports, update_report_status
from sentiment import analyze_sentiment

app = Flask(__name__)
app.secret_key = 'your_secret_key_here' # Change this in production

# Configuration
DATABASE = 'reports.db'
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Admin credentials (configured via environment variables)
ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', '')

# Initialize database on startup
init_db()

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    # Redirect to the report page as the main entry point
    return redirect(url_for('report'))

@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        platform = request.form.get('platform')
        description = request.form.get('description')
        location = request.form.get('location')
        screenshot_path = None

        # Handle file upload
        if 'screenshot' in request.files:
            file = request.files['screenshot']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Prepend timestamp to filename to avoid collisions
                timestamp_prefix = datetime.now().strftime('%Y%m%d%H%M%S_')
                unique_filename = timestamp_prefix + filename
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                screenshot_path = unique_filename # Store relative path for serving

        # Basic validation
        if not description:
            # Render report page again with an error message
            return render_template('report.html', error='Description is required.', platforms=['Instagram', 'WhatsApp', 'Snapchat', 'Facebook', 'Twitter', 'Other'])

        # Analyze sentiment
        sentiment = analyze_sentiment(description)

        # Add report to database
        report_id = add_report(platform, description, location, screenshot_path, sentiment)

        # Redirect to confirmation page
        return redirect(url_for('confirm', report_id=report_id))

    # GET request: Render the report form
    platforms = ['Instagram', 'WhatsApp', 'Snapchat', 'Facebook', 'Twitter', 'Other']
    return render_template('report.html', platforms=platforms)

@app.route('/confirm/<int:report_id>')
def confirm(report_id):
    return render_template('confirm.html', report_id=report_id)

@app.route('/help')
def help_page():
    helplines = [
        {'name': 'National Cybercrime Reporting Portal', 'number': '155260', 'details': 'For financial cyber fraud.'},
        {'name': 'Cyberbullying Helpline India', 'number': '1800-110-031', 'details': 'Specific helpline (check availability/validity).'}, # Note: This number might be illustrative, verify actual helplines.
        {'name': 'Childline India', 'number': '1098', 'details': 'For children in distress.'},
        {'name': 'Police Helpline', 'number': '112', 'details': 'Emergency services.'}
    ]
    tips = [
        {'title': 'Don\'t Respond', 'text': 'Responding can escalate the situation. Bullies often seek a reaction.'},
        {'title': 'Save the Evidence', 'text': 'Take screenshots, save messages, emails, and posts. Record dates and times.'},
        {'title': 'Block the Bully', 'text': 'Use privacy settings to block communication from the person.'},
        {'title': 'Report the Incident', 'text': 'Report to the platform (social media, game, etc.) and consider reporting to authorities.'},
        {'title': 'Talk to Someone', 'text': 'Share what\'s happening with a trusted friend, family member, counselor, or teacher.'}
    ]
    youtube_videos = [
        {'id': 'YOUR_YOUTUBE_VIDEO_ID_1', 'title': 'Cyberbullying Awareness Video 1'}, # Replace with actual YouTube video IDs
        {'id': 'YOUR_YOUTUBE_VIDEO_ID_2', 'title': 'Cyberbullying Awareness Video 2'}
    ]
    gov_links = [
        {'url': 'https://cybercrime.gov.in/', 'text': 'National Cybercrime Reporting Portal'},
        {'url': 'https://www.ncert.nic.in/pdf/publication/misc/ciet/cyberbullying.pdf', 'text': 'NCERT Guidelines on Cyberbullying (PDF)'} # Example link, verify current official resources
    ]
    return render_template('help.html', helplines=helplines, tips=tips, youtube_videos=youtube_videos, gov_links=gov_links)

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid Credentials'
            return render_template('admin_login.html', error=error)

    # GET request: Render login form
    return render_template('admin_login.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login'))

    reports = get_reports()
    filtered_reports = reports

    # Handle filtering/searching
    search_query = request.args.get('search', '').lower()
    filter_platform = request.args.get('platform', '')
    filter_status = request.args.get('status', '')
    filter_sentiment = request.args.get('sentiment', '')

    if search_query:
        filtered_reports = [r for r in filtered_reports if search_query in str(r['id']).lower() or search_query in r['platform'].lower() or search_query in r['description'].lower() or search_query in r['location'].lower()]
    if filter_platform:
        filtered_reports = [r for r in filtered_reports if r['platform'] == filter_platform]
    if filter_status:
        filtered_reports = [r for r in filtered_reports if r['status'] == filter_status]
    if filter_sentiment:
        filtered_reports = [r for r in filtered_reports if r['sentiment'] == filter_sentiment]

    # Handle status update POST request (if submitted from dashboard)
    if request.method == 'POST':
        report_id = request.form.get('report_id')
        new_status = request.form.get('status')
        if report_id and new_status:
            try:
                update_report_status(int(report_id), new_status)
                # Redirect back to dashboard, preserving filters if possible
                return redirect(url_for('dashboard', search=search_query, platform=filter_platform, status=filter_status, sentiment=filter_sentiment))
            except Exception as e:
                print(f"Error updating status: {e}") # Log error
                # Optionally add an error message to the template

    # Prepare data for template
    report_statuses = ['Pending', 'Seen', 'Resolved']
    sentiment_options = ['Neutral', 'Warning', 'Severe']
    platforms = sorted(list(set([r['platform'] for r in reports if r['platform']]))) # Get unique platforms for filter dropdown

    return render_template('dashboard.html', reports=filtered_reports, statuses=report_statuses, sentiments=sentiment_options, platforms=platforms,
                           current_search=search_query, current_platform=filter_platform, current_status=filter_status, current_sentiment=filter_sentiment)

@app.route('/dashboard/export')
def export_reports():
    if not session.get('logged_in'):
        return redirect(url_for('admin_login'))

    reports = get_reports()

    if not reports:
        return "No reports to export", 404

    # Convert list of dicts to pandas DataFrame
    df = pd.DataFrame(reports)

    # Define CSV file path
    csv_filename = 'cybershield_reports.csv'
    csv_filepath = os.path.join('/tmp', csv_filename) # Use /tmp or a designated temp dir

    # Write DataFrame to CSV
    df.to_csv(csv_filepath, index=False)

    # Send the file
    return send_file(csv_filepath, as_attachment=True, attachment_filename=csv_filename)

@app.route('/admin-logout')
def admin_logout():
    session.pop('logged_in', None)
    return redirect(url_for('admin_login'))

if __name__ == '__main__':
    # Use debug=True for development. Set debug=False and use a production server like Gunicorn/Waitress for production.
    app.run(debug=True)
