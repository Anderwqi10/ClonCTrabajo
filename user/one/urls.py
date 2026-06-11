from django.urls import path
from . import views

urlpatterns = [
    
    path('home/<int:user_id>/', views.user_home, name='user_home'),  
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('home_candidato/', views.home_candidato, name='home_candidato'),
    path('home_empleador/', views.home_empleador, name='home_empleador'),
    path('home_admin/', views.home_admin, name='home_admin'),
    path('completar-perfil-candidato/', views.completar_perfil_candidato, name='completar_perfil_candidato'),
    path('postular/<int:oferta_id>/', views.postular_oferta, name='postular_oferta'),
    path('editar_perfil_candidato/', views.editar_perfil_candidato, name='editar_perfil_candidato'),
    path('crear_oferta/', views.crear_oferta, name='crear_oferta'),
    path('ver_ofertas/', views.ver_ofertas, name='ver_ofertas'),
    path('postularse/<int:oferta_id>/', views.postularse, name='postularse'),
    path('mis_postulaciones/', views.mis_postulaciones, name='mis_postulaciones'),
    path('ver_postulaciones_empleador/', views.ver_postulaciones_empleador, name='ver_postulaciones_empleador'),
    path('ver_perfil_candidato/<int:candidato_id>/', views.ver_perfil_candidato, name='ver_perfil_candidato'),
    path('contactar_candidato/<int:candidato_id>/', views.contactar_candidato, name='contactar_candidato'),
    path('contactar/<int:candidato_id>/', views.enviar_mensaje, name='enviar_mensaje'),
    path('conversacion/<int:receptor_id>/', views.ver_conversacion, name='ver_conversacion'),
    path('analisis/', views.ver_analisis, name='ver_analisis')

    
]
