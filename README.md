# CyberShield

CyberShield is a web application built with Flask that allows users to anonymously report cyberbullying incidents and provides an admin dashboard for tracking and managing these reports. It also includes a help and awareness page with resources.

## Features

*   **Anonymous Reporting:** Users can submit incidents without revealing their identity.
*   **Incident Details:** Capture platform, description, location, and optional screenshot.
*   **Unique Report ID:** Each report is assigned a unique ID.
*   **Sentiment Analysis:** Reports are automatically categorized as Neutral, Warning, or Severe based on description sentiment.
*   **Admin Dashboard:** Secure login for administrators to view, filter, search, and update report statuses.
*   **CSV Export:** Export reports data from the dashboard.
*   **Help & Awareness:** A public page with helplines, tips, and resources.
*   **Responsive UI:** Built with Bootstrap for a mobile-friendly experience.
*   **Dark Mode:** Modern dark theme styling.

## Technology Stack

*   **Backend:** Flask (Python)
*   **Database:** SQLite
*   **Sentiment Analysis:** TextBlob (Python)
*   **Frontend:** HTML, CSS, Bootstrap (via CDN), Jinja2 Templates

## Setup and Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd CyberShield
    ```

2.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    *   On Windows:

        ```bash
        venv\Scripts\activate
        ```

    *   On macOS and Linux:

        ```bash
        source venv/bin/activate
        ```

4.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

5.  **Initialize the database:**

    The database (`reports.db`) will be automatically created and initialized when you run the application for the first time.

6.  **Run the Flask application:**

    ```bash
    flask run
    ```

    The application will typically run on `http://127.0.0.1:5000/`.

## Usage

*   **Anonymous Reporting:** Go to `/report` (or the root URL `/`). Fill out the form and submit.
*   **Help & Awareness:** Go to `/help` to find resources.
*   **Admin Login:** Go to `/admin-login`. Use the hardcoded credentials:
    *   Username: `admin`
    *   Password: `admin123`
*   **Admin Dashboard:** After logging in, you will be redirected to `/dashboard`. Here you can view, filter, search, update statuses, and export reports.

## Project Structure

```
CyberShield/
├── app.py             # Main Flask application
├── database.py        # Database initialization and operations
├── sentiment.py       # Sentiment analysis logic
├── requirements.txt   # Python dependencies
├── README.md          # Project documentation
├── static/
│   ├── style.css      # Custom CSS for dark mode
│   └── uploads/       # Directory for uploaded screenshots (created automatically)
└── templates/
    ├── base.html      # Base template for common structure (Navbar, Bootstrap links)
    ├── report.html    # Report submission form
    ├── confirm.html   # Report confirmation page
    ├── admin_login.html # Admin login form
    ├── dashboard.html # Admin dashboard
    └── help.html      # Help and Awareness page
```

## Notes

*   The admin credentials are hardcoded for simplicity. In a production environment, use a proper authentication system with hashed passwords.
*   The sentiment analysis is basic and can be improved with more sophisticated NLP techniques or a larger keyword list.
*   Error handling and input validation are basic. Enhance these for a production application.
*   The screenshot upload stores files locally. For a scalable application, consider cloud storage.
*   Remember to replace placeholder YouTube video IDs in `templates/help.html` with actual relevant videos.
*   Verify the helpline numbers and government links in `templates/help.html` as they may change.

## Contributing

This is a basic implementation. Contributions are welcome to improve features, security, UI, and add more robust error handling.

## License

This project is open source and available under the [MIT License](LICENSE). (Note: A LICENSE file is not included in this output, but you should add one).
