# LearnHub

LearnHub is a beginner-friendly Flask learning platform demo with a polished UI. It includes a landing page, course catalog, course detail pages, enrolled courses view, profile area, signup/login, and a protected dashboard backed by MongoDB.

## Features

- Home page with hero section and featured courses
- Course listing page
- Individual course detail page
- Enrolled courses dashboard
- Profile page
- Signup and login pages
- Protected dashboard after authentication
- MongoDB user storage with session-based login
- Responsive, modern styling

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows use: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python app.py
   ```

4. Open the app in your browser:
   ```text
   http://localhost:5000
   ```

## MongoDB Setup

The app stores user accounts in MongoDB. By default it uses `mongodb://localhost:27017/learnhub`.

If you use a different database URI, set the `MONGODB_URI` environment variable before running the app:

```bash
export MONGODB_URI='mongodb://username:password@host:port/learnhub'
```

On Windows PowerShell:

```powershell
$env:MONGODB_URI = 'mongodb://username:password@host:port/learnhub'
```

The `SIGNUP`, `LOGIN`, and protected dashboard pages will then work with MongoDB.
