from django.db import models
from django.utils.text import slugify

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name='Título')
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    content = models.TextField(verbose_name='Contenido')
    excerpt = models.TextField(max_length=300, verbose_name='Resumen')
    band_artist = models.CharField(max_length=100, verbose_name='Artista/Banda')
    venue = models.CharField(max_length=100, verbose_name='Lugar del Concierto', blank=True)
    event_date = models.DateField(verbose_name='Fecha del Evento', null=True, blank=True)
    image = models.ImageField(upload_to='blog/', verbose_name='Imagen Destacada')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Creado')
    updated = models.DateTimeField(auto_now=True, verbose_name='Actualizado')
    published = models.BooleanField(default=True, verbose_name='Publicado')
    
    class Meta:
        verbose_name = 'Post de Blog'
        verbose_name_plural = 'Posts de Blog'
        ordering = ['-created']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title
