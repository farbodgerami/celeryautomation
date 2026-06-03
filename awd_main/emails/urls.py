from django.urls import path, include
from . import views

urlpatterns = [
    path("send-email/", views.send_email, name="send_email"),
    path("track/click/<uneque_id>/", views.track_click, name="track_click"),
    path("track/open/<uneque_id>/", views.track_open, name="track_open"),
    path("track/dashboard/", views.track_dashboard, name="track_dashboard"),
]
