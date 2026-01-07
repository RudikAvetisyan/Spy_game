from django.urls import path, include
from . import views



urlpatterns = [

    path("", views.welcome_view, name='welcome'),
    path("timer/<int:timer>", views.timer_view, name="timer"),
    path("roles/<int:gamer_count>/<int:spy_count>/<int:timer>", views.game_view, name="roles"),
]