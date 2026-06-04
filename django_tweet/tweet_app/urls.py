from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    
    path('', views.listtweet,name="listtweet"), 
    path('logout/', views.custom_logout, name='logout'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('deletetweet/<int:id>',views.deletetweet,name="deletetweet"),
    path("like/<int:tweet_id>/", views.like_tweet, name="like_tweet"),
    path('profile/', views.profile, name='profile'),
    path('profile/<str:filter>/', views.profile, name='profile'),

    # path('addtweetbyform/', views.addtweetbyfrom,name="addtweetbyform"),
   
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
