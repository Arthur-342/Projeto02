from django.db import models

class TypesInstitution(models.TextChoices):
    CINICA = 'C', ('Clínica')
    HOSPITAL = 'H', ('Hospital')
    UNID_MODEL = 'UM', ('Unidade Móvel')

class Institution(models.Model):
    name = models.CharField(max_length=120)
    site = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=15)
    email = models.EmailField(max_length=120)
    itype = models.CharField(max_length=2, choices=TypesInstitution.choices, default=TypesInstitution.HOSPITAL)

    def __str__(self):
        return f'{self.itype} - {self.name}'
