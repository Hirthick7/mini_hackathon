Job Board with Application Tracking
A web application built with Flask and MongoDB that allows companies to post job openings, candidates to apply, and HR to manage application statuses (applied, shortlisted, interview, rejected). Features include user authentication (login/signup), job search, filtering, pagination, and a responsive design with modern alignment and styling.
Features

User Authentication: Sign up and log in as a candidate or company/HR.
Job Posting: Companies can post job openings with title, description, location, and category.
Job Application: Candidates can apply to jobs with one-click submission.
Application Management: Companies can view and update application statuses.
Search and Filter: Search jobs by title and filter by location or category.
Pagination: Browse large job lists with paginated results.
Responsive Design: Clean, modern UI with consistent alignment using CSS Grid and Flexbox.

Project Structure
job_board/
├── app.py
├── templates/
│   ├── login.html
│   ├── signup.html
│   ├── home.html
│   ├── post_job.html
│   ├── applications.html
└── requirements.txt


app.py: Main Flask application with backend logic.
templates/: HTML templates for the web interface.
requirements.txt: Python dependencies.

Requirements

Python 3.8+: Install from python.org.
MongoDB: Install Community Edition from mongodb.com and ensure it's running (default: localhost:27017).
pip: Python package manager (included with Python).
Dependencies (listed in requirements.txt):flask==2.3.3
pymongo==4.6.3
werkzeug==2.3.7



Setup Instructions

Clone or Create the Project Directory:

Create a directory named job_board.
Place app.py, the templates/ folder with all HTML files, and requirements.txt in it.


Install MongoDB:

Download and install MongoDB Community Edition.
Start MongoDB: Run mongod in a terminal or configure it as a service.
Verify it's running on localhost:27017 (default) or update the MongoDB URI in app.py if using a different host/port or cloud service (e.g., MongoDB Atlas).


Install Python Dependencies:
pip install -r requirements.txt


Update MongoDB URI (if needed):

In app.py, replace the MongoDB connection line:client = MongoClient('mongodb://localhost:27017/')

with your MongoDB URI, e.g., mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority for MongoDB Atlas.
If using a custom database name, update db = client.jobboard to db = client.your_db_name.


Secure the Secret Key:

In app.py, replace 'your_secret_key_here' with a secure random string:app.secret_key = 'your_secure_random_key'  # Generate using Python: secrets.token_hex(16)




Run the Application:
python app.py


The app runs on http://localhost:5000 (default). If port 5000 is in use, modify app.run(port=5001) in app.py.



Usage

Access the App:
Open http://localhost:5000 in a browser.


Sign Up:
Go to /signup to create an account as a candidate or company.


Log In:
Use /login to access your account.


As a Candidate:
Browse jobs, search by title, filter by location/category, and apply to jobs.


As a Company:
Post jobs via /post_job.
View and update application statuses at /applications/<job_id>.


Log Out:
Use the logout link to end your session.



Screenshots

Home Page: Displays job listings with search, filter, and pagination.
Login/Signup: Centered forms with modern styling.
Post Job: Clean form for companies to add job openings.
Applications: Organized list of applications with status updates.

Troubleshooting

MongoDB Connection Error: Ensure MongoDB is running (mongod) and the URI in app.py is correct.
Module Not Found: Run pip install -r requirements.txt again.
Port Conflict: Change the port in app.run() if 5000 is in use.
Template Not Found: Verify all HTML files are in the templates folder.
Contact: For issues, raise a GitHub issue or contact the developer.

Notes

The app uses MongoDB collections: users, jobs, applications (created automatically).
The UI is styled with CSS Grid and Flexbox for alignment, with a responsive design for mobile and desktop.
Colors: Blue (#007bff) for links/buttons, Green (#28a745) for positive actions, Yellow (#ffc107) for status updates, Red (#dc3545) for errors.

Contributing
Contributions are welcome! Please:

Fork the repository.
Create a feature branch.
Submit a pull request with clear descriptions of changes.

License
This project is licensed under the MIT License.