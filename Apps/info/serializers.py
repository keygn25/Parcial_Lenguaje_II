from rest_framework import serializers
from Apps.info.models import apuesta, eventos, trans, usuario

class usuarioSerializer (serializers.ModelSerializer):
    class Meta:
        model=usuario
        fields=[
            'nombre',
            'apellido',
            'correo',
            'num',
            'saldo'
    ]

class eventosSerializer (serializers.ModelSerializer):
    class Meta:
        model=eventos
        fields=[
            'nombre_eventos'
    ]

class apuestaSerializer (serializers.ModelSerializer):
    class Meta:
        model=apuesta
        fields=[
            'monto_apuesta'
    ]

class transSerializer (serializers.ModelSerializer):
    class Meta:
        model=trans
        fields=[
            'monto_cuotas',
            'depositar',
            'retirar'
    ]