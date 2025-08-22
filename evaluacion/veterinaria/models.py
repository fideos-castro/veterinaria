from django.db import models

# Create your models here.
class Personas(models.Model):
    id_personas = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)
    contraseña = models.CharField(max_length=128)

    class Meta:
        managed = False
        db_table = 'personas'


class Tipo(models.Model):
    id_tipo = models.AutoField(primary_key=True)
    cargo = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tipo'


class Usuarios(models.Model):
    id_personas = models.ForeignKey(Personas, models.DO_NOTHING, db_column='id_personas', blank=True, null=True)
    id_tipo = models.ForeignKey(Tipo, models.DO_NOTHING, db_column='id_tipo', blank=True, null=True)
    usuario = models.CharField(max_length=45)
    pass_field = models.CharField(db_column='pass', max_length=45)  # Field renamed because it was a Python reserved word.

    class Meta:
        managed = False
        db_table = 'usuarios'