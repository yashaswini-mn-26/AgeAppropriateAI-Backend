from django.urls import path
from .views import submit_story

urlpatterns = [
    path("submit-story/", submit_story),
]
