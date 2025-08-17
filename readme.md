DRF TensorFlow Image Inference API

This is a simple Django REST Framework project for performing image inference using a pre-trained TensorFlow model. Users can send an image file via a POST request and get predictions from the model.

---

Project Structure:

drf-ml-project/
|
├─ drf_ml/                   # Django project
│   ├─ drf_ml/               # Django settings
│   │   ├─ settings.py
│   │   ├─ urls.py
│   ├─ inference/            # App for image inference
│   │   ├─ views.py
│   │   ├─ urls.py
│   │   └─ ml_assets/
│   │       └─ model.h5     # Pre-trained model
│   └─ manage.py
├─ env/                      # Python virtual environment
├─ requirements.txt

---

Requirements:

- Python 3.11+
- TensorFlow 2.x
- Django 5.x
- Django REST Framework

Install dependencies via:

pip install -r requirements.txt

---

Setup & Run:

1. Activate Virtual Environment:

# Windows
.\env\Scripts\activate

# Linux / Mac
source env/bin/activate

2. Run Django Server:

python manage.py runserver

Server will start at: http://127.0.0.1:8000/



API Endpoint:

POST /api/inference/

- Description: Send an image file for model inference.
- Request (multipart/form-data):

Key   | Value
------|------
file  | image file

- Response (JSON):

{
    "prediction": [[0.1, 0.9]]  # Example output
}

- Example using curl:

curl -X POST http://127.0.0.1:8000/api/ \
  -F "file=@/path/to/image.jpg"




Author:

Muhammad Zohaib Ali
Machine Learning & Django Developer
