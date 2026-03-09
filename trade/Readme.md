1) Create Virtual environment
python -m venv venv

2) Activate venv
source venv/bin/activate

3) install requirements
pip install -r requirements.txt

4) Connect with db

5) Makemigration
python manage.py makemigrations

6) migrate
python manage.py migrate

7) Run app
python manage.py runserver

8) Start Celery Worker
celery -A trade worker -l info -P solo

9) Start Celery beat
celery -A trade beat -l info

10) Make sure rabbitmq is installed and running in system for Queue task