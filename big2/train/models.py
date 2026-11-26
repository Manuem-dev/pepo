from django.forms import PasswordInput
from django.db.models import CharField
from django.db import models

# Create your models here.

class Formation(models.Model):
    deb_n = 'débutant'
    int_n = 'intermédiaire'
    adv_n = 'avancé'

    LEVEL_CHOICES = [
        (deb_n, 'Débutant'),
        (int_n, 'Intermédiaire'),
        (adv_n, 'Avancé'),
    ]
    image = models.ImageField(upload_to="formationImg/",null=True, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    time = models.IntegerField(default=1)
    level = models.CharField(max_length=100, choices=LEVEL_CHOICES, default=None)
    

    def save(self,*args, **kwargs):
        if self.time < 1 or self.time is None:
            self.time = 1
        super().save(*args, **kwargs)
        

    def __str__(self):
        return self.title
    



    
