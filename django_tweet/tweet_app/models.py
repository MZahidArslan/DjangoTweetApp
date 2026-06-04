from django.db import models
from django.contrib.auth.models import User

class tweet(models.Model):
    username = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    message = models.CharField(max_length=100)
    likes = models.ManyToManyField(User, related_name="liked_tweets", blank=True)

    def __str__(self):
        return f"Tweet nick: {self.username} Message:{self.message}"
    
    def total_likes(self):
        return self.likes.count()


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profil_image = models.ImageField(
        upload_to="profile_pics/",
        default="profile_pics/default_user_profile.svg"
    )

    def __str__(self):
        return self.user.username
