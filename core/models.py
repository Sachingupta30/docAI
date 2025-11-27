from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Document(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	original_name = models.CharField(max_length=255)
	uploaded_at = models.DateTimeField(auto_now_add=True)
	file_path = models.CharField(max_length=500 , null=True, blank=True)  
	vector_id = models.TextField(null=True, blank=True)  # store vector DB chunk IDs

	def __str__(self):
		return self.original_name