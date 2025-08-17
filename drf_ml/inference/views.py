from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
from PIL import Image

MODEL_PATH = os.path.join(os.path.dirname(__file__), "ml_assets/axial_best.hdf5")
model = load_model(MODEL_PATH, compile=False)  # compile=False added

class InferenceView(APIView):
    def post(self, request):
        try:
            file = request.FILES['file']
            img = Image.open(file).convert('RGB')
            img = img.resize((128,128))
            img_array = np.array(img)/ 255.0
            img_array = np.expand_dims(img_array, axis=0)

            prediction = model.predict(img_array)
            result = prediction.tolist()

            return Response({"prediction": result}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
