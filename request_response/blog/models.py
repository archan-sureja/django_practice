from django.db import models
from django.utils.timezone import now

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(default=now)
    objects = models.Manager()
    def to_dict(self):
        return {
            "id":self.id,
            "title" : self.title,
            "content" : self.content,
            "created_at" : self.created_at.strftime("%Y-%m-%d %H:%M:%S")
        }
