from django.db import models

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('conciertos', 'Conciertos'),
        ('retratos', 'Retratos de Artistas'),
        ('backstage', 'Backstage'),
        ('festivales', 'Festivales'),
    ]
    
   
    title = models.CharField(max_length=200, verbose_name='Título')
    description = models.TextField(verbose_name='Descripción')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name='Categoría')
    band_artist = models.CharField(max_length=100, verbose_name='Artista/Banda', blank=True)
    location = models.CharField(max_length=100, verbose_name='Lugar', blank=True)
    
   
    image = models.ImageField(upload_to='projects/', verbose_name='Imagen')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Creado')
    updated = models.DateTimeField(auto_now=True, verbose_name='Actualizado')
    
    class Meta:
        verbose_name = 'Proyecto Fotográfico'
        verbose_name_plural = 'Proyectos Fotográficos'
        ordering = ['-created']
    
    def __str__(self):
        return f"{self.title} - {self.band_artist}"
