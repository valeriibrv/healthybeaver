from django.urls import path

from .views import BeaverLoginView, BeaverLogoutView, SignUpView

app_name = 'account'

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', BeaverLoginView.as_view(), name='login'),
    path('logout/', BeaverLogoutView.as_view(), name='logout'),
]
