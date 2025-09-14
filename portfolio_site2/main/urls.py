from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # accounts
    path('accounts/signup/', views.signup_view, name='signup'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),

    # site features
    path('subscribe/', views.subscribe_view, name='subscribe'),
    path('reviews/add/', views.add_review_view, name='add_review'),
]
