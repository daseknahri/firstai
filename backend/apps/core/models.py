from django.db import models
from django.contrib.auth.models import User

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class ContentSource(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    url = models.URLField()
    original_text = models.TextField(blank=True)
    title = models.CharField(max_length=255, blank=True)
    
    # Status tracking
    is_processed = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.username} - {self.url}"

class GeneratedPost(BaseModel):
    PLATFORM_CHOICES = [
        ('TWITTER', 'Twitter Thread'),
        ('LINKEDIN', 'LinkedIn Post'),
    ]
    
    source = models.ForeignKey(ContentSource, on_delete=models.CASCADE, related_name='posts')
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    content = models.TextField()
    
    def __str__(self):
        return f"{self.platform} - {self.source.title}"
