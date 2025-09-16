# Minimal Flask app for AWS Elastic Beanstalk

This is a tiny Flask application ready to deploy on AWS Elastic Beanstalk (Python platform).

## Local run

```bash
python -m venv .venv
.venv\\Scripts\\activate  # Windows PowerShell
pip install -r requirements.txt
python application.py
```

Open `http://localhost:8000` and `http://localhost:8000/health`.

### To-do app usage

- Visit `http://localhost:8000` to add, toggle, and delete tasks.
- Data is stored in a local SQLite file `todo.db`.

## Deploy to Elastic Beanstalk (two easy options)

### Option A: Console upload (zip)

1. Zip the project contents (include `application.py`, `wsgi.py`, `requirements.txt`, `runtime.txt`, and the `templates/` folder).
2. In the AWS Console → Elastic Beanstalk → Create application:
   - Platform: Python
   - Platform branch: Python 3.11 (or newer that matches `runtime.txt`)
   - Upload your zip
3. Wait for environment to become healthy, then open the provided URL.

### Option B: EB CLI (optional)

```bash
pip install awsebcli --upgrade
eb init --platform python-3.11 --region <your-region>
eb create beanstalk-flask-env
eb open
```

## Notes

- Beanstalk detects the WSGI callable named `application` via `wsgi.py` or `application.py`.
- Health endpoint: `/health` returns `{ "status": "ok" }`.
- The to-do list uses SQLite (`todo.db`). For multi-instance production, replace with RDS.

















































ec2 setup commands:
sudo apt update
sudo apt install mysql-server
sudo systemctl status mysql
sudo mysql

ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'place-your-password-here';
FLUSH PRIVILEGES;

CREATE DATABASE mysql_aws;
USE mysql_aws;
