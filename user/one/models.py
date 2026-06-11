from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Perfil(models.Model):
    OPCIONES_ROL = [
        ('empleador', 'Empleador'),
        ('candidato', 'Candidato'),
        ('admin', 'Administrador'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=20, choices=OPCIONES_ROL, default='candidato')
    empresa = models.CharField(max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    ciudad = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.rol})"


@receiver(post_save, sender=User)
def crear_perfil_usuario(sender, instance, created, **kwargs):
    if created:
        if instance.is_superuser:
            Perfil.objects.create(user=instance, rol='admin')
        else:
            Perfil.objects.create(user=instance, rol='candidato')



class Empresa(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    sector = models.CharField(max_length=100, blank=True, null=True)
    direccion = models.CharField(max_length=150, blank=True, null=True)
    sitio_web = models.URLField(blank=True, null=True)
    user_create = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='empresas_creadas')

    def __str__(self):
        return self.nombre


class Empleador(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    empresa = models.CharField(max_length=100, blank=True, null=True)
    ciudad = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.user.username

class OfertaTrabajo(models.Model):
    MODALIDADES = [
        ('Presencial', 'Presencial'),
        ('Remoto', 'Remoto'),
        ('Híbrido', 'Híbrido'),
    ]

    empleador = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ofertas')
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    salario = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    ubicacion = models.CharField(max_length=100)
    modalidad = models.CharField(max_length=20, choices=MODALIDADES, default='Presencial')
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.empleador.username}"


    def __str__(self):
        return f"{self.titulo} ({self.empleador.empresa.nombre})"


class Postulacion(models.Model):
    candidato = models.ForeignKey(User, on_delete=models.CASCADE, related_name="postulaciones")
    oferta = models.ForeignKey(OfertaTrabajo, on_delete=models.CASCADE, related_name="postulaciones")
    fecha_postulacion = models.DateTimeField(auto_now_add=True)
    notificado = models.BooleanField(default=False)  

    def __str__(self):
        return f"{self.candidato.username} -> {self.oferta.titulo}"





class Mensaje(models.Model):
    emisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mensajes_enviados", default=1)
    receptor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mensajes_recibidos", default=1)
    contenido = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)


    
class PerfilCandidato(models.Model):
    perfil = models.OneToOneField(Perfil, on_delete=models.CASCADE, related_name='perfil_candidato')
    descripcion = models.TextField(null=True, blank=True)
    experiencia = models.TextField(null=True, blank=True)
    ubicacion = models.CharField(max_length=100, null=True, blank=True)
    disponibilidad = models.CharField(max_length=50, null=True, blank=True)
    curriculum = models.FileField(upload_to='curriculums/', null=True, blank=True)

    def __str__(self):
        return f"Perfil de {self.perfil.user.username}"

class AnalisisIA(models.Model):
    candidato = models.ForeignKey(User, on_delete=models.CASCADE)
    oferta = models.ForeignKey(OfertaTrabajo, on_delete=models.CASCADE)
    resultado = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
