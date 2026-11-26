from django.db import models

# Create your models here.

class Formation(models.Model):
    """
    Modèle représentant une formation.
    Contient les informations générales comme le titre, la description, le niveau, etc.
    """
    
    # Constantes pour les niveaux de difficulté
    deb_n = 'débutant'
    int_n = 'intermédiaire'
    adv_n = 'avancé'

    # Choix possibles pour le champ 'level'
    LEVEL_CHOICES = [
        ('déb', 'Débutant'),
        ('inter', 'Intermédiaire'),
        ('av', 'Avancé'),
    ]
    
    # Champs de la base de données
    image = models.ImageField(upload_to="formationImg/", null=True, blank=True) # Image de couverture
    title = models.CharField(max_length=200) # Titre de la formation
    description = models.TextField() # Description détaillée
    time = models.IntegerField(default=1) # Durée estimée (en heures par exemple)
    level = models.CharField(max_length=100, choices=LEVEL_CHOICES, default=None) # Niveau de difficulté
    

    def save(self, *args, **kwargs):
        """
        Surcharge de la méthode save pour ajouter une validation personnalisée.
        Si le temps est inférieur à 1 ou non défini, on le force à 1.
        """
        if self.time < 1 or self.time is None:
            self.time = 1
        super().save(*args, **kwargs) # Appel de la méthode save originale
        

    def __str__(self):
        """
        Représentation textuelle de l'objet (utilisé dans l'admin Django par exemple).
        """
        return self.title

class Module(models.Model):
    """
    Modèle représentant un module dans une formation.
    Une formation peut avoir plusieurs modules (Relation One-to-Many).
    """
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE, related_name='modules') # Lien vers la formation parente
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0) # Pour gérer l'ordre d'affichage des modules

    class Meta:
        ordering = ['order'] # Trie automatiquement les modules par ordre croissant

    def __str__(self):
        return f"{self.title} ({self.formation.title})"

class Chapter(models.Model):
    """
    Modèle représentant un chapitre (leçon) dans un module.
    Un module peut avoir plusieurs chapitres.
    """
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='chapters') # Lien vers le module parent
    title = models.CharField(max_length=200)
    duration = models.CharField(max_length=50, help_text="Ex: 15:45") # Durée de la vidéo/leçon
    video_url = models.URLField(blank=True, null=True) # Lien vers la vidéo (YouTube, etc.)
    order = models.PositiveIntegerField(default=0) # Pour gérer l'ordre des chapitres

    class Meta:
        ordering = ['order'] # Trie automatiquement les chapitres par ordre croissant

    def __str__(self):
        return self.title

    def get_next_chapter(self):
        """
        Récupère le chapitre suivant.
        Regarde d'abord dans le même module, sinon passe au premier chapitre du module suivant.
        """
        # 1. Chercher le prochain chapitre dans le même module (ordre supérieur)
        next_chapter = Chapter.objects.filter(module=self.module, order__gt=self.order).order_by('order').first()
        if next_chapter:
            return next_chapter
        
        # 2. Si pas de chapitre suivant dans le module, chercher le prochain module de la formation
        next_module = Module.objects.filter(formation=self.module.formation, order__gt=self.module.order).order_by('order').first()
        if next_module:
            # Retourner le premier chapitre de ce nouveau module
            return next_module.chapters.first()
        
        return None # C'était le dernier chapitre de la formation

    def get_previous_chapter(self):
        """
        Récupère le chapitre précédent.
        Regarde d'abord dans le même module, sinon passe au dernier chapitre du module précédent.
        """
        # 1. Chercher le chapitre précédent dans le même module (ordre inférieur)
        prev_chapter = Chapter.objects.filter(module=self.module, order__lt=self.order).order_by('-order').first()
        if prev_chapter:
            return prev_chapter
        
        # 2. Si pas de chapitre précédent, chercher le module précédent
        prev_module = Module.objects.filter(formation=self.module.formation, order__lt=self.module.order).order_by('-order').first()
        if prev_module:
            # Retourner le dernier chapitre de ce module précédent
            return prev_module.chapters.last()
        
        return None # C'était le premier chapitre de la formation
