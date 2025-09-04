from django.db import models

# Create your models here.
class MusicXMLFile(models.Model):
    file = models.FileField(upload_to='music_xml/')
    name = models.CharField(max_length=255)
    solfa = models.TextField(blank=True, null=True)
    treble = models.TextField(blank=True, null=True)
    bass = models.TextField(blank=True, null=True)
    flattened_soprano_solfa = models.TextField(blank=True, null=True)
    flattened_alto_solfa = models.TextField(blank=True, null=True)
    flattened_tenor_solfa = models.TextField(blank=True, null=True)
    flattened_bass_solfa = models.TextField(blank=True, null=True)
def __str__(self):
        return self.file.name