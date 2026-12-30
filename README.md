# I NEED MONEY AI

A mobile-friendly web app for exploring business ideas and low-cost earning opportunities.

## Features
- Business idea suggestions
- Location-based ideas
- Customer acquisition plans
- Marketing recommendations
- Mobile-friendly interface

## Technology
Python, Flask, HTML, CSS and Gunicorn.

## Run locally
Install Python, then run:
```bash
pip install -r requirements.txt
python app.py
```

## Deploy on Render
1. Upload the project files to a GitHub repository.
2. Create a new Web Service on Render and connect the repository.
3. Set the runtime to Python.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Select a free instance if available and deploy.

## Project structure
```text
app.py
requirements.txt
README.md
.gitignore
templates/
    index.html
```

## Current version
The starter app uses a built-in business idea library, not a live AI model. Suggestions do not guarantee earnings.

## License
MIT
****
