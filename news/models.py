from django.db import models

# Create your models here.


from django.db import models
from django.utils.text import slugify

class Kategoriya(models.Model):
    nomi = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.nomi

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nomi)
        super().save(*args, **kwargs)

class Yangilik(models.Model):
    kategoriya = models.ForeignKey(Kategoriya, on_delete=models.CASCADE)

    sarlavha = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    qisqa_tavsif = models.TextField()
    kontent = models.TextField()
    nashr_sanasi = models.DateTimeField(auto_now_add=True)
    rasm = models.ImageField(upload_to='news_images/', blank=True, null=True)

    class Meta:
        verbose_name_plural = "Yangiliklar"
        ordering = ['-nashr_sanasi']

    def __str__(self):
        return self.sarlavha

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.sarlavha)
        super().save(*args, **kwargs)