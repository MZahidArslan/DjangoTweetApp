from django.shortcuts import render ,redirect
from . import models
from tweet_app.models import tweet
from django.urls import reverse,reverse_lazy
from tweet_app.forms import addtweetform
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView
from .forms import MyLoginForm
from .forms import signupform
from django.shortcuts import get_object_or_404, redirect
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import tweet
from .forms import ProfileUpdateForm 
from .models import tweet, UserProfile 
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages



# Create your views here.

@login_required(login_url='/login/')
def listtweet(request):
    if request.method == "POST":
        massage = request.POST.get("massage")
        if massage:
            models.tweet.objects.create(username=request.user, message=massage)
            return redirect(reverse('tweetapp:listtweet'))

    all_tweets = models.tweet.objects.all()
    tweet_dict = {"tweets": all_tweets}
    return render(request, "tweet_app/listtweet.html", context=tweet_dict)


    
def profile(request):
    user_obj=request.user
    return render(request,"tweet_app/profile.html" ,{"profile_user": user_obj})    
    
def custom_logout(request):
    logout(request)
    return redirect('/')    



@login_required
def deletetweet(request,id):
    tweet=models.tweet.objects.get(pk=id)
    if request.user == tweet.username:
        models.tweet.objects.filter(id=id).delete()
        return redirect('tweetapp:listtweet')

@login_required
def like_tweet(request, tweet_id):
    tw = get_object_or_404(tweet, id=tweet_id)

    if request.user in tw.likes.all():
        tw.likes.remove(request.user)
        liked = False
    else:
        tw.likes.add(request.user)
        liked = True

    return JsonResponse({
        "liked": liked,
        "total_likes": tw.likes.count()
    })

@login_required(login_url="/login/")
# URL'den gelen 'filter' parametresini yakalıyoruz
def profile(request, filter=None): 
    user_obj = request.user
    profile_instance, created = UserProfile.objects.get_or_create(user=user_obj)
    
    # Varsayılan olarak kullanıcının kendi tweet'lerini göster
    if filter == 'likes':
        # Kullanıcının beğendiği tweet'leri (liked_tweets ilişkisi ile) filtrele
        tweets_to_show = user_obj.liked_tweets.all().order_by('-id')
        active_filter = 'likes'
    else:
        # Kendi tweet'lerini filtrele (filter=None veya başka bir şey ise)
        tweets_to_show = tweet.objects.filter(username=user_obj).order_by('-id')
        active_filter = 'my_tweets'
    
    # -----------------------------------------------------
    # POST İŞLEME MANTIĞI (Form güncelleme, önceki adımlardan)
    # -----------------------------------------------------
    if request.method == 'POST':
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile_instance)
        
        if p_form.is_valid():
            p_form.save()
            messages.success(request, 'Profil fotoğrafınız başarıyla güncellendi!')
            # Başarılı POST sonrası varsayılan profile yönlendir
            return redirect('tweetapp:profile') 
        else:
            messages.error(request, 'Lütfen geçerli bir resim dosyası seçiniz.')
            
    else:
        # GET isteği için formu hazırla
        p_form = ProfileUpdateForm(instance=profile_instance)
        
    context = {
        "profile_user": user_obj,
        "tweets": tweets_to_show, # Filtrelenmiş listeyi gönder
        "p_form": p_form,
        "active_filter": active_filter # Hangi butonun aktif olduğunu şablona bildir
    }

    return render(request, "tweet_app/profile.html", context)


class MyLoginView(LoginView):
    template_name = "registration/login.html"
    authentication_form = MyLoginForm    

class SignUpView(CreateView):
    form_class=signupform
    success_url=reverse_lazy('login')
    template_name="registration/signup.html"




# def addtweetbyfrom(request):
#     if request.method == "POST":
#         form = addtweetform(request.POST)
#         if form.is_valid():
#             nickname = form.cleaned_data["nickname_input"]
#             message = form.cleaned_data["message_input"]
#             models.tweet.objects.create(nickname=nickname, message=message)
#             return redirect(reverse('tweetapp:listtweet'))
#         else:
#             print("error in form")
#             return render(request, "tweet_app/addtweetbyfrom.html", {"form": form})

#     else:
#         form = addtweetform()
#         return render(request, "tweet_app/addtweetbyfrom.html", {"form": form})


