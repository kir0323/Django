from django.urls import path
from .views import home, get_user, add_user

urlpatterns = [
    path('', home),
    path('user/<int:user_id>', get_user),
    path('add/', add_user, name='add_person'),
]
