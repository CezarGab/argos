from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI, File
from ninja.files import UploadedFile
import asyncio
import requests
import os
import shutil
from asgiref.sync import sync_to_async
from argos import views
from django.conf import settings
from django.http import JsonResponse, HttpResponse
from .settings import BASE_URL
from argos.services.offmark_service import OffmarkService
from argos.services.cryptography_service import CryptographyService
from argos.services.cmua_service import CMUAWatermarkService
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from asgiref.sync import sync_to_async
import cProfile
import pstats
from ninja.pagination import paginate
from ninja import Schema, ModelSchema
from argos.models import Video
import hashlib
from ninja.responses import codes_4xx
from ninja.security import django_auth, django_auth_superuser

api = NinjaAPI(auth=django_auth)  

    
class ErrorSchema(Schema):
    message: str

def get_video_link(request, video_filename):
    video_path = f'/video-watermarked/{video_filename}'
    video_url = video_path
    return JsonResponse({'video_url': video_url})

@api.get("/watermarked_video/{video_id}", response={404: ErrorSchema, 401: ErrorSchema})
def watermark_video(request, video_id: int):
    """
    Retrieve a watermarked video by its video_id, putting the request user fingerprint on it.
    This endpoint checks if the video exists in the database and if the file is present in the filesystem.
    """
    criptography_service = CryptographyService()
    
    video = Video.objects.filter(video_id=video_id)
    
    if not video.exists():
        return 404, {"message": f"Video id {video_id} not found."}
    else:
        video = video.get()
    
    video_path = video.video_path
    if not os.path.exists(video_path):
        return 404, {"message": f"Video not found, but it is registered in the database. The file might have been moved or deleted."}
    
    if not request.user or not request.user.id:
        return 401, {"message": "Unauthorized: user is not authenticated."}
    
    payload_watermark = criptography_service.encrypt_id(request.user.id)
    
    timestamp_now = datetime.now().strftime("%Y%m%d%H%M%S")
    output_filename = f"{timestamp_now}_user{request.user.id}_video{video_id}"
    output_filename = hashlib.sha256(output_filename.encode()).hexdigest()[:16] + ".mp4"
    output_path = os.path.join("media", "watermarked", output_filename)
    
    offmark_service = OffmarkService()
    offmark_service.mark(video_path, payload_watermark, output_path)
    
    response_video_url = get_video_link(request, output_filename)
    return response_video_url

class UserInfoSchema(ModelSchema):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email','date_joined', 'last_login', 'is_active', 'is_staff', 'is_superuser']

class DetectedUserSchema(Schema):
    output_log: str
    detected_user: UserInfoSchema

@api.post("/watermark_detection", response={200: DetectedUserSchema, 422: ErrorSchema}, auth=django_auth_superuser)
def watermark_detection(request, file: UploadedFile = File(...)):    
    upload_directory = os.path.join('.\\media', 'uploaded_to_detection')
    os.makedirs(upload_directory, exist_ok=True)

    uploaded_video_path = os.path.join(upload_directory, file.name)
    abs_uploaded_video_path = os.path.abspath(uploaded_video_path)
    with open(abs_uploaded_video_path, 'wb') as f:
        shutil.copyfileobj(file.file, f)
    
    offmark_service = OffmarkService()
    
    criptography_service = CryptographyService()
    payload_watermark = criptography_service.encrypt_id(1)

    output_string, output_log = offmark_service.detect_encrypted_id_frames(abs_uploaded_video_path, payload_watermark)
    output_string = int(output_string) if output_string else None
    detected_user = User.objects.filter(id=output_string)
    
    if detected_user.exists():
        detected_user = detected_user.get()
        return 200, {"output_log": output_log, "detected_user": detected_user}
    else:
        return 422, {"message": "Unable to detect user fingerprint in this video. Please check if it is a video originated from Argos and try again."}
    
    
from datetime import datetime 
from typing import List

class VideoSchema(ModelSchema):
    class Meta:
        model = Video
        fields = "__all__"

@api.get("/uploaded_videos", response=List[VideoSchema]) 
@paginate
def uploaded_videos(request, exclude_video_id: int = None):
    """
    Retrieve a list of uploaded videos. It **supports pagination** and allows for the exclusion of a specific video by its id.
    """
    return Video.objects.filter(is_active=True).exclude(video_id=exclude_video_id)

class SuccessSchema(Schema):
    message: str
    
@api.post("/toggle_user_access/", response={404: ErrorSchema, 200: SuccessSchema}, auth=django_auth_superuser)
def toggle_user_access(request, user_id: int, grant_access: bool):
    """
    Activates or deactivates user access based on the 'grant_access' flag.
    """
    user = User.objects.filter(id=user_id)
    if not user.exists():
        return 404, {"message": f"User id {user_id} not found."}
    
    user = user.get()
    user.is_active = grant_access
    if not grant_access:
        user.is_staff = False
        user.is_superuser = False

    action = "activated with success." if grant_access else "deactivated with success."
    user.save()
    return 200, {"message": f"User {user.username} {action}."}

@api.post("/toggle_video_active/", response={404: ErrorSchema, 200: SuccessSchema}, auth=django_auth_superuser)
def toggle_video_active(request, video_id: int, set_active: bool):
    """
    Activates or deactivates a video access based on the 'set_active' flag.
    """
    video = Video.objects.filter(video_id=video_id)
    if not video.exists():
        return 404, {"message": f"Video id {video_id} not found."}
    
    video = video.get()
    video.is_active = set_active
    video.save()
    return 200, {"message": f"Video {video.title} {'activated' if set_active else 'deactivated'} with success."}

class UploadedVideoSchema(Schema):
    video_id: int
    message: str
    
@api.post("/upload_video", response={200: UploadedVideoSchema}, auth=django_auth)
def upload_video(request, file: UploadedFile = File(...), include_cmua_watermark: bool = False, video_title: str = None):
    """
    Upload a video to the system, optionally providing the title and whether or not to include the watermark against deepfakes.
    """
    upload_directory = os.path.join('.\\media', 'raw')
    os.makedirs(upload_directory, exist_ok=True)

    uploaded_video_path = os.path.join(upload_directory, file.name)
    abs_uploaded_video_path = os.path.abspath(uploaded_video_path)
    
    with open(abs_uploaded_video_path, 'wb') as f:
        shutil.copyfileobj(file.file, f)
    
    if include_cmua_watermark:
        cmua_service = CMUAWatermarkService()
        # crie um path para o video com a marca d'água:
        cmua_abs_uploaded_video_path = os.path.join('.\\media', 'raw-cmua-processed', file.name)
        cmua_service.apply_perturbation_to_video(abs_uploaded_video_path, cmua_abs_uploaded_video_path)
        abs_uploaded_video_path = cmua_abs_uploaded_video_path
        
    new_video = Video.objects.create(title=video_title if video_title else file.name, video_path=abs_uploaded_video_path, created_by=request.user, include_cmua_watermark=include_cmua_watermark)
    new_video.save()
    
    return 200, {"video_id": new_video.video_id, "message": "Video uploaded with success."}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
    path("", views.index, name="index"),
    path("video/<int:video_id>/", views.index, name="video"),
    path("sidebar-login/", views.sidebar_login, name="sidebar_login"),
    path("logout/", views.logout_view, name="logout"),
    path("video-watermarked/<str:video_filename>", views.video_view, name="video_view"),
]
