from django.db import models

# Create your models here.


# Create your models here.
class Pessoa(models.Model):
    nome = models.CharField(max_length=50)
    telefone = models.IntegerField()
    email = models.IntegerField()
    qtd_pessoa = models.IntegerField()
    def __str__(self):
        return f"{self.nome} {self.telefone} {self.email} {self.qtd_pessoa}"