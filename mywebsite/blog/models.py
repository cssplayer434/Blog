from django.db import models

class Category(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField()
    icon = models.CharField(max_length=50, default='fa-tag')
    class Meta:
        ordering=('title',)
        verbose_name_plural='Categories'

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return '/%s/' % self.slug

class Post(models.Model):
    ACTIVE='active'
    DRAFT='draft'
    STATUS_CHOICES=(
        (ACTIVE, 'Active'),
        (DRAFT,'Draft')
    )
    category=models.ForeignKey(Category,related_name='posts',on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    slug = models.SlugField()
    intro=models.TextField()
    body=models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default=ACTIVE)
    image=models.ImageField(upload_to='uploads/',blank=True, null=True)
    views = models.IntegerField(default=0)
    
    class Meta:
        ordering=('-created_at',)

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return '/%s/%s/' % (self.category.slug, self.slug)
    @property
    def reading_time(self):
        words_per_minute = 200 # Average reading speed
        word_count = len(self.body.split())
        reading_time = word_count / words_per_minute
        return max(1, round(reading_time))

class Comment(models.Model):
    post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE)
    name= models.CharField(max_length=255)
    email = models.EmailField()
    body= models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name