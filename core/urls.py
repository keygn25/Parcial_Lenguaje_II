"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from Apps.info.views import actualizar, actualizar_apuesta,crear, crear_apuesta, crear_eventos,eliminar, eliminar_apuesta, eliminar_eventos,listar, listar_apuesta, listar_eventos

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/lista/',listar,name='lista-usuario'),
    path('api/crear/',crear,name='crear-usuario'),
    path('api/actualizar/<int:pk>/',actualizar,name='actualizar-usuario'),
    path('api/eliminar/<int:pk>/',eliminar,name='eliminar-usuario'),
    path('api/lista_apuesta/',listar_apuesta,name='lista-apuesta'),
    path('api/crear_apuesta/',crear_apuesta,name='crear-apuesta'),
    path('api/actualizar_apuesta/<int:pk>/',actualizar_apuesta,name='actualizar-apuesta'),
    path('api/eliminar_apuesta/<int:pk>/',eliminar_apuesta,name='eliminar-apuesta'),
    path('api/lista_eventos/',listar_eventos,name='lista-eventos'),
    path('api/crear_eventos/',crear_eventos,name='crear-eventos'),
    path('api/eliminar_eventos/<int:pk>/',eliminar_eventos,name='eliminar-eventos'),
]



