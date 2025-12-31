
from django.urls import path
from .views import registerView, loginView, logoutView, profileView, change_pass, set_pass
urlpatterns = [
    path('register/', registerView, name='register'),
    path('profile/', profileView, name='profile'),
    path('login/', loginView, name='login'),
    path('logout/', logoutView, name='logout'),
    path('change_pass/', change_pass, name='change_pass'),
    path('set_pass/', set_pass, name='set_pass')

]
