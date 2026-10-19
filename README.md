# Demo Exam

The repository was established to prepare for demo exam

## Stack

- Python 3.10+
- Django 5.2
- SQLite

## Install and run

1. Clone repository and go to file folder:
```commandline
   git clone <link to the repostitory>
   cd DE
```
2. Make and activate Virtual Environment:
```commandline
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Linux / macOS
```
3. Install dependencies:
```commandline
   pip install -r requirements.txt
```
4. Run server:
```commandline
   python manage.py runserver
```
5. Open http://127.0.0.1:8000/