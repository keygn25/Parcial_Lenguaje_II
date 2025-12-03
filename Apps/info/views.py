from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from Apps.info.models import apuesta, eventos, usuario
from Apps.info.serializers import apuestaSerializer, eventosSerializer, usuarioSerializer
from django.db import transaction
from django.db.models import ProtectedError

# Create your views here.

@api_view(['GET'])
def listar (request):
    try:
        lista=usuario.objects.all()
        serializer=usuarioSerializer(lista,many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'error':'Error al listar usuarios: ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def crear (request):
    try:
        with transaction.atomic():
            serializer=usuarioSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_201_CREATED)
            else:
                serializer.save()
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   
    except Exception as e:
        return Response({'error':'Error al crear usuario: ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['PUT'])
def actualizar (request, pk =None):
    try:
        with transaction.atomic():
            llave=usuario.objects.select_for_update().get(id_usuario=pk)
            serializer=usuarioSerializer(llave,data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({"respuesta":"Actualizado correctamente","data":serializer.data},status=status.HTTP_200_OK)
            else:
                serializer.save()
                return Response({"respuesta":"Actualizado fallida","data":serializer.data},status=status.HTTP_409_CONFLICT)
    except usuario.DoesNotExist:
        return Response({'error':'Usuario no encontrado'},status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error':'Error interno del servidor ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['DELETE'])
def eliminar (request, pk =None):
    try:
        with transaction.atomic():
            llave=usuario.objects.select_for_update().get(id_usuario=pk)
            llave.delete()
            return Response({"respuesta":"Eliminado correctamente"},status=status.HTTP_204_NO_CONTENT)
    except usuario.DoesNotExist:
        return Response({'error':'Usuario inexistente'},status=status.HTTP_404_NOT_FOUND)
    except ProtectedError:
        return Response({'error':'No se puede eliminar el usuario porque está relacionado con otros registros.'},status=status.HTTP_409_CONFLICT)
    except Exception as e:
        return Response({'error':'Error interno del servidor ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)


#######################################################

@api_view(['GET'])
def listar_apuesta (request):
    try:
        lista=apuesta.objects.all()
        serializer=apuestaSerializer(lista,many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'error':'Error al listar apuesta: ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def crear_apuesta(request):
    try:
        with transaction.atomic():
            serializer=apuestaSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_201_CREATED)
            else:
                serializer.save()
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   
    except Exception as e:
        return Response({'error':'Error al crear apuesta: ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['PUT'])
def actualizar_apuesta (request, pk =None):
    try:
        with transaction.atomic():
            llave=apuesta.objects.select_for_update().get(id_apuesta=pk)
            serializer=apuestaSerializer(llave,data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({"respuesta":"Actualizado correctamente","data":serializer.data},status=status.HTTP_200_OK)
            else:
                serializer.save()
                return Response({"respuesta":"Actualizado fallida","data":serializer.data},status=status.HTTP_409_CONFLICT)
    except apuesta.DoesNotExist:
        return Response({'error':'Usuario no encontrado'},status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error':'Error interno del servidor ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['DELETE'])
def eliminar_apuesta (request, pk =None):
    try:
        with transaction.atomic():
            llave=apuesta.objects.select_for_update().get(id_usuario=pk)
            llave.delete()
            return Response({"respuesta":"Eliminado correctamente"},status=status.HTTP_204_NO_CONTENT)
    except apuesta.DoesNotExist:
        return Response({'error':'Apuesta inexistente'},status=status.HTTP_404_NOT_FOUND)
    except ProtectedError:
        return Response({'error':'No se puede eliminar la apuesta porque está relacionada con otros registros.'},status=status.HTTP_409_CONFLICT)
    except Exception as e:
        return Response({'error':'Error interno del servidor ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

########################################################

@api_view(['GET'])
def listar_eventos (request):
    try:
        lista=eventos.objects.all()
        serializer=eventosSerializer(lista,many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'error':'Error al listar eventos: ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def crear_eventos (request):
    try:
        with transaction.atomic():
            serializer=eventosSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_201_CREATED)
            else:
                serializer.save()
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   
    except Exception as e:
        return Response({'error':'Error al crear evento', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['DELETE'])
def eliminar_eventos (request, pk =None):
    try:
        with transaction.atomic():
            llave=eventos.objects.select_for_update().get(id_evento=pk)
            llave.delete()
            return Response({"respuesta":"Eliminado correctamente"},status=status.HTTP_204_NO_CONTENT)
    except eventos.DoesNotExist:
        return Response({'error':'Evento inexistente'},status=status.HTTP_404_NOT_FOUND)
    except ProtectedError:
        return Response({'error':'No se puede eliminar el evento porque está relacionado con otros registros.'},status=status.HTTP_409_CONFLICT)
    except Exception as e:
        return Response({'error':'Error interno del servidor ', "detalle":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
