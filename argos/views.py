from django.shortcuts import render
from django.http import FileResponse
from django.contrib.auth import logout
from django.http import HttpResponseRedirect

from argos.forms import auth_form
from argos.models import *
from django.shortcuts import redirect
from django.contrib.admin import site
from django.contrib.auth import login
import os

def index(request, video_id=1):
    authentication_form=auth_form.UserLoginForm()
        
    video_info = Video.objects.get(video_id=video_id)
    video_info.view_count += 1
    video_info.save()
    
    see_also_videos = Video.objects.filter(is_active=True).exclude(video_id=video_id)
    
    context = {'authentication_form': authentication_form, "video_info": video_info, "see_also_videos": see_also_videos}    
    return render(request, 'index.html', context)

def sidebar_login(request):
    if request.method == 'POST':
        authentication_form = auth_form.UserLoginForm(data=request.POST)
        
        if not authentication_form.is_bound:
            authentication_form.add_error(None, 'Please enter a correct username and password. Note that both fields may be case-sensitive.')
        if authentication_form.is_valid():
            user = authentication_form.get_user()  # Obtém o usuário autenticado
            login(request, user)
        context = {'authentication_form': authentication_form}
        
        return render(request, 'partials/_login_form.html', context)

def logout_view(request):
    site.logout(request)
    return redirect('index')        

def video_view(request, video_filename):
    video_path = 'media/out.mp4'
    video_path = os.path.join('media', 'watermarked', video_filename)
    return FileResponse(open(video_path, 'rb'), content_type='video/mp4')