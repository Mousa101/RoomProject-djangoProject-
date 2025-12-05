from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('login/', views.loginPage,name= "loginPage"),
    path('register/',views.registerUser, name="registerUser" ),
    path('logout/',views.logoutUser,name="logoutUser"),
    path('room/<int:pk>',views.room,name="room"),
    path('create_room/', views.createRoom ,name="create-room"),
    path('update-room/<str:pk>/', views.updateRoom ,name="update-room"),
    path('update-msg/<str:pk>/', views.updateMessage ,name="update-msg"),
    path('delete-room/<str:pk>/', views.deleteRoom ,name="delete-room"),
    path('delete-msg/<int:pk>/', views.deleteMessage ,name="delete-msg"),
    path("user-profile/<int:pk>/",views.userProfile,name="user-profile")


]