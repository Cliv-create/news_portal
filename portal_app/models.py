from django.db import models

class Category(models.Model):
    # Category name
    name = models.CharField(max_length=100)
    # Description
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class News(models.Model):
    # Link to the category
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')
    title = models.CharField(max_length=200)
    
    # store just the filename (in static/images)
    image_filename = models.CharField(max_length=100, default='default.jpg')
    
    full_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title