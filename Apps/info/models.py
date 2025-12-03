from django.db import models

# Create your models here.

class usuario(models.Model):
    id_usuario=models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=10)
    apellido=models.CharField(max_length=10)
    correo=models.EmailField(default='')
    num=models.IntegerField(null=True) 
    saldo=models.DecimalField(max_digits=10, decimal_places=2)

class eventos(models.Model):
    id_eventos=models.AutoField(primary_key=True)
    nombre_eventos=models.CharField(max_length=20)
    
class apuesta(models.Model):
    id_apuestas=models.AutoField(primary_key=True)
    monto_apuesta=models.IntegerField(null=False)
    
class trans(models.Model):
    id_trans=models.AutoField(primary_key=True)
    monto_cuotas=models.OneToOneField(apuesta,on_delete=models.PROTECT) #aqui
    depositar=models.DecimalField(max_digits=10, decimal_places=2)
    retirar=models.DecimalField(max_digits=10, decimal_places=2)

