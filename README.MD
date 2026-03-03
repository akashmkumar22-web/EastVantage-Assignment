# Address Book API

## Setup

1. Create virtual environment

python -m venv venv

2. Activate

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Run server

uvicorn app.main:app --reload

5. Open Swagger

http://127.0.0.1:8000/docs