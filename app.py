# app.py
from flask import Flask, request, redirect, url_for, render_template, session, flash
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a secure random key in production

client = MongoClient('mongodb+srv://hirthick07:bapcx5j97s@cluster0.4ympx62.mongodb.net/')
db = client.jobboard

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = db.users.find_one({'username': username})
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = str(user['_id'])
            session['role'] = user['role']
            return redirect('/')
        flash('Invalid credentials')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']
        if db.users.find_one({'username': username}):
            flash('Username taken')
        else:
            password_hash = generate_password_hash(password)
            inserted_id = db.users.insert_one({
                'username': username,
                'password_hash': password_hash,
                'role': role
            }).inserted_id
            session['user_id'] = str(inserted_id)
            session['role'] = role
            return redirect('/')
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/')
def home():
    page = int(request.args.get('page', 1))
    per_page = 10
    search = request.args.get('search', '')
    location = request.args.get('location', '')
    category = request.args.get('category', '')
    query = {}
    if search:
        query['title'] = {'$regex': search, '$options': 'i'}
    if location:
        query['location'] = {'$regex': location, '$options': 'i'}
    if category:
        query['category'] = {'$regex': category, '$options': 'i'}
    total = db.jobs.count_documents(query)
    jobs_cursor = db.jobs.find(query).skip((page - 1) * per_page).limit(per_page)
    jobs = list(jobs_cursor)
    for job in jobs:
        job['_id'] = str(job['_id'])
        job['company_id'] = str(job['company_id'])
    return render_template(
        'home.html',
        jobs=jobs,
        page=page,
        total=total,
        per_page=per_page,
        search=search,
        location=location,
        category=category,
        user_role=session.get('role'),
        user_id=session.get('user_id')
    )

@app.route('/post_job', methods=['GET', 'POST'])
def post_job():
    if 'user_id' not in session or session['role'] != 'company':
        return redirect('/login')
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        location = request.form['location']
        category = request.form['category']
        db.jobs.insert_one({
            'title': title,
            'description': description,
            'location': location,
            'category': category,
            'company_id': ObjectId(session['user_id'])
        })
        flash('Job posted successfully')
        return redirect('/')
    return render_template('post_job.html')

@app.route('/apply/<job_id>', methods=['POST'])
def apply(job_id):
    if 'user_id' not in session or session['role'] != 'candidate':
        return redirect('/login')
    existing_app = db.applications.find_one({
        'job_id': ObjectId(job_id),
        'candidate_id': ObjectId(session['user_id'])
    })
    if existing_app:
        flash('You have already applied to this job')
    else:
        db.applications.insert_one({
            'job_id': ObjectId(job_id),
            'candidate_id': ObjectId(session['user_id']),
            'status': 'applied'
        })
        flash('Application submitted successfully')
    return redirect('/')

@app.route('/applications/<job_id>')
def applications(job_id):
    if 'user_id' not in session or session['role'] != 'company':
        return redirect('/login')
    job = db.jobs.find_one({
        '_id': ObjectId(job_id),
        'company_id': ObjectId(session['user_id'])
    })
    if not job:
        flash('Not authorized to view this job\'s applications')
        return redirect('/')
    apps_cursor = db.applications.find({'job_id': ObjectId(job_id)})
    apps = list(apps_cursor)
    for app in apps:
        app['_id'] = str(app['_id'])
        candidate = db.users.find_one({'_id': ObjectId(app['candidate_id'])})
        app['candidate_name'] = candidate['username'] if candidate else 'Unknown'
    return render_template('applications.html', apps=apps, job_id=job_id)

@app.route('/update_status/<app_id>', methods=['POST'])
def update_status(app_id):
    if 'user_id' not in session or session['role'] != 'company':
        return redirect('/login')
    status = request.form['status']
    app = db.applications.find_one({'_id': ObjectId(app_id)})
    if not app:
        flash('Application not found')
        return redirect('/')
    job = db.jobs.find_one({
        '_id': ObjectId(app['job_id']),
        'company_id': ObjectId(session['user_id'])
    })
    if not job:
        flash('Not authorized')
        return redirect('/')
    db.applications.update_one(
        {'_id': ObjectId(app_id)},
        {'$set': {'status': status}}
    )
    flash('Status updated')
    return redirect(f'/applications/{str(app["job_id"])}')

if __name__ == '__main__':
    app.run(debug=True)