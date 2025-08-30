from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Ativacao(models.Model):
    token = models.CharField(max_length=64)
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    ativo = models.BooleanField(default=False)
def __str__(self):
    return self.user.username

# explicação de cada linha de codidgo:
# 1. Importa o módulo models do Django para criar modelos de banco de dados.
# 2. Define a classe Ativacao que herda de models.Model, representando uma tabela no banco de dados.
# 3. Cria um campo token do tipo CharField com tamanho máximo de 64 caracteres.
# 4. Cria um campo user que é uma chave estrangeira referenciando o modelo User, com ação de exclusão DO_NOTHING.
# 5. Cria um campo ativo do tipo BooleanField com valor padrão False.       
