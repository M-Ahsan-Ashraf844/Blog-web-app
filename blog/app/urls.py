from django.urls import path
from . import views
urlpatterns = [
    path('',views.user_login, name='login'),
    path('signup',views.user_signup, name='signup'),
    path('blog',views.blog, name='blog'),
    path('profile',views.profile, name='profile'),
    path('logout',views.views_logout,name='logout'),
    path('delete/<int:post_id>/',views.delete,name='delete'),
    path('update/<int:post_id>/',views.update,name='update'),
    path('search',views.search,name='search'),

]
