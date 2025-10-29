from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.TenantSignUpView.as_view(), name='tenant-signup'),
]