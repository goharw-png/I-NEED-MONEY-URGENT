# I NEED MONEY
A free-start business idea prototype built with Flask. It uses a fixed idea library, not a live AI model or real-time local market data. No paid API required.

## Run locally
Install Python 3.10 or newer.
```
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000

## Deploy on Render
1. Upload all project files, including the templates folder, to a GitHub repository.
2. Create a new Web Service on Render and connect the repository.
3. Select Python.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Deploy. Choose a free instance if available.
7. Open the service URL and check `/health`.

This prototype does not guarantee earnings. It does not process payments or contact customers.
