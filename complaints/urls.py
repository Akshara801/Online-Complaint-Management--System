from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.UserRegisterView.as_view(), name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('complaint/new/', views.ComplaintCreateView.as_view(), name='submit_complaint'),
    path('complaints/', views.ComplaintListView.as_view(), name='complaint_list'),
    path('complaint/<int:pk>/', views.ComplaintDetailView.as_view(), name='complaint_detail'),
    path('complaint/<int:pk>/update/', views.ComplaintUpdateView.as_view(), name='update_complaint'),
]
