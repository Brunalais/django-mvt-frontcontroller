from django.db import models

class Tutor(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=11, unique=True)
    telefone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.nome} ({self.cpf})"

class Animal(models.Model):
    ESPECIES = [
        ('Cachorro', 'Cachorro'),
        ('Gato', 'Gato'),
        ('Outro', 'Outro'),
    ]
    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIES)
    raca = models.CharField(max_length=50, blank=True)
    idade = models.PositiveIntegerField()
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE, related_name='animais')

    def __str__(self):
        return f"{self.nome} - {self.especie}"
