from django.urls import path
from .views import InferenceView

urlpatterns = [
    path('inference/', InferenceView.as_view(), name='inference'),
]
