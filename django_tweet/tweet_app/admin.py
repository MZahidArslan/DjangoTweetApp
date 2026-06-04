from django.contrib import admin
from tweet_app.models import tweet,UserProfile
# Register your models here.
# admin şifre 1234Muco.29

class TweetAdmin (admin. ModelAdmin):
    fieldsets = [
    ('Message Group',{"fields":["message"]}),
    ('Nickname Group',{"fields":["nickname"]})
    ]
    #fields = ['message', 'nickname']

admin.site.register(tweet,TweetAdmin )
admin.site.register(UserProfile)