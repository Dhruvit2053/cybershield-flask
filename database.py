import sqlite3
from datetime import datetime

DATABASE = 'reports.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row # Return rows as dict-like objects
    return db

# This is not strictly needed with the simple init_db below, but good practice for larger apps
# @app.teardown_appcontext
# def close_db(error):
#     db = getattr(g, '_database', None)
#     if db is not None:
#         db.close()

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                platform TEXT,
                description TEXT NOT NULL,
                location TEXT,
                screenshot_path TEXT,
                timestamp TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                sentiment TEXT NOT NULL DEFAULT 'Neutral'
            )
        ''')
        conn.commit()

def add_report(platform, description, location, screenshot_path, sentiment):
    timestamp = datetime.now().isoformat()
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO reports (platform, description, location, screenshot_path, timestamp, status, sentiment)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (platform, description, location, screenshot_path, timestamp, 'Pending', sentiment))
        conn.commit()
        # Get the last inserted row ID
        report_id = cursor.lastrowid
    return report_id

def get_reports():
    with sqlite3.connect(DATABASE) as conn:
        conn.row_factory = sqlite3.Row # Ensure rows are dict-like
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM reports ORDER BY timestamp DESC')
        reports = [dict(row) for row in cursor.fetchall()] # Convert Row objects to dictionaries
    return reports

def update_report_status(report_id, status):
    valid_statuses = ['Pending', 'Seen', 'Resolved']
    if status not in valid_statuses:
        raise ValueError(f"Invalid status: {status}. Must be one of {valid_statuses}")

    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE reports
            SET status = ?
            WHERE id = ?
        ''', (status, report_id))
        conn.commit()

# Example usage (for testing database functions directly)
if __name__ == '__main__':
    init_db()
    print("Database initialized.")

    # Add a dummy report
    # report_id = add_report('Test Platform', 'This is a test description.', 'Test Location', None, 'Neutral')
    # print(f"Added report with ID: {report_id}")

    # Get all reports
    # all_reports = get_reports()
    # print("All reports:")
    # for r in all_reports:
    #     print(r)

    # Update status (replace 1 with an actual report ID)
    # try:
    #     update_report_status(1, 'Seen')
    #     print("Updated status for report 1.")
    # except Exception as e:
    #     print(f"Could not update status: {e}")

    pass # Keep the file runnable but don't execute examples by default
