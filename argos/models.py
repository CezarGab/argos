from django.db import models
from django.contrib.auth.models import User

class Video(models.Model):
    video_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    video_path = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User,  on_delete=models.DO_NOTHING)
    view_count = models.IntegerField(default=0)
    include_cmua_watermark = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'videos'
        
    def __str__(self):
        return self.title
