from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import LogoutView, RegisterView, ProfileView, Check_User, CustomTokenObtainPairView
urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('get-token/',CustomTokenObtainPairView.as_view(),name='auth-token'),
    path('token-refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('check-user/',Check_User.as_view(),name="check-user"),
    path('logout/',LogoutView.as_view(),name="logout")
    ]