from django.db import models

class Medico(models.Model):
    nome = models.CharField(max_length=200)
    crm = models.CharField(max_length=20)
    especialidade = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nome

class Paciente(models.Model):
    nome = models.CharField(max_length=200)
    data_nascimento = models.DateField()
    cpf = models.CharField(max_length=14)
    telefone = models.CharField(max_length=20)
    medicos = models.ManyToManyField(Medico)  # relação N:N

    def __str__(self):
        return self.nome
