from django.urls import path
from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name="index"), 
    path('signup/', views.signup, name="signup"), 
    path('login/', views.LoginView.as_view(), name="login"), 
    path('friends/', views.FriendsView.as_view(), name="friends"), 
    path('talkroom/<user_id>', views.talkroom, name="talkroom"), 
    path('settings/', views.settings, name="settings"), 
    path('username_change/', views.username_change, name="username_change"), 
    path('username_change_done/', views.username_change_done, name="username_change_done"),
    path('email_change/', views.email_change, name="email_change"), 
    path('email_change_done/', views.email_change_done, name="email_change_done"),
    path('password_change/', views.password_change.as_view(), name="password_change"),
    path('password_change_done/', views.password_change_done.as_view(), name="password_change_done"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("icon_change/", views.icon_change, name="icon_change"), 
    path("icon_change_done/", views.icon_change_done, name="icon_change_done"), 
]