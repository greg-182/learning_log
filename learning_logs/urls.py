"""Defines URL patterns for learning_logs."""

from django.urls import path

from . import views

app_name = 'learning_logs'   # namespace for URLs
urlpatterns = [                        # list of individual pages that can be requested from learning_logs app.
    # Home page
    path('', views.index, name='index'),
    # page that shows all topics.
    path('topics/', views.topics, name='topics'),
    # Detail page for a single topic.
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]
