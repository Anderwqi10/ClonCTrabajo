import os
from http import client
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import AnalisisIA, Perfil, PerfilCandidato, Postulacion, OfertaTrabajo, Postulacion, Mensaje, Empleador
from .forms import PerfilCandidatoForm, OfertaTrabajoForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from PyPDF2 import PdfReader
import openai




def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            try:
                perfil = Perfil.objects.get(user=user)
                
            
                if perfil.rol == 'admin':
                    return redirect('home_admin')
                elif perfil.rol == 'empleador':
                    return redirect('home_empleador')
                else:
                    
                    if not hasattr(perfil, 'perfil_candidato'):
                        return redirect('completar_perfil_candidato')
                    return redirect('home_candidato')

            except Perfil.DoesNotExist:
                messages.error(request, "El usuario no tiene un perfil asignado.")
                return redirect('login')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'usuarios/login.html')



def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya existe.')
            return redirect('register')


        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        messages.success(request, 'Usuario registrado exitosamente. Ya puedes iniciar sesión.')
        return redirect('login')

    return render(request, 'usuarios/register.html')



@login_required
def home_admin(request):
    perfil = Perfil.objects.get(user=request.user)
    return render(request, 'home_admin.html', {'usuario': request.user, 'perfil': perfil})


@login_required
def home_empleador(request):
    ofertas = OfertaTrabajo.objects.filter(empleador=request.user)
    postulaciones_recientes = Postulacion.objects.filter(oferta__in=ofertas, notificado=False)
    perfil = Perfil.objects.get(user=request.user)


    postulaciones_recientes.update(notificado=True)

    return render(request, 'home_empleador.html', {
        'usuario': request.user,
        'ofertas': ofertas,
        'postulaciones_recientes': postulaciones_recientes,
        'perfil': perfil
    })



@login_required
def home_candidato(request):
    postulaciones = Postulacion.objects.filter(candidato=request.user)
    perfil = Perfil.objects.get(user=request.user)
    ofertas = OfertaTrabajo.objects.all()
    return render(request, 'home_candidato.html', {'usuario': request.user, 'perfil': perfil, 'ofertas': ofertas, 'postulaciones': postulaciones})





@login_required
def completar_perfil_candidato(request):
    perfil = request.user.perfil

    if perfil.rol != 'candidato':
        messages.error(request, "Solo los candidatos pueden completar este formulario.")
        return redirect('login')

    if hasattr(perfil, 'perfil_candidato'):
        return redirect('home_candidato')

    if request.method == 'POST':
        form = PerfilCandidatoForm(request.POST)
        if form.is_valid():
            perfil_candidato = form.save(commit=False)
            perfil_candidato.perfil = perfil
            perfil_candidato.save()
            messages.success(request, 'Tu perfil se ha completado correctamente.')
            return redirect('home_candidato')
    else:
        form = PerfilCandidatoForm()

    return render(request, 'usuarios/completar_perfil_candidato.html', {'form': form})



@login_required
def user_home(request, user_id):
    if request.user.id != user_id:
        messages.error(request, "No tienes permiso para acceder a este perfil.")
        return redirect('login')

    return render(request, 'usuarios/home.html', {'user': request.user})


@login_required
def postular_oferta(request, oferta_id):
    oferta = get_object_or_404(OfertaTrabajo, id=oferta_id)
    usuario = request.user

    if Postulacion.objects.filter(usuario=usuario, oferta=oferta).exists():
        messages.info(request, 'Ya te has postulado a esta oferta.')
    else:
        Postulacion.objects.create(usuario=usuario, oferta=oferta, estado='pendiente')
        messages.success(request, 'Te has postulado exitosamente.')

    return redirect('home_candidato')

@login_required
def editar_perfil_candidato(request):
    perfil = request.user.perfil  
    perfil_candidato, creado = PerfilCandidato.objects.get_or_create(perfil=perfil)
    

    if request.method == 'POST':
        form = PerfilCandidatoForm(request.POST, instance=perfil_candidato)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil de candidato actualizado correctamente.")
            return redirect('home_candidato')
    else:
        form = PerfilCandidatoForm(instance=perfil_candidato)

    return render(request, 'editar_perfil_candidato.html', {
        'form': form,
        'usuario': request.user,
        'perfil': perfil,
        
    })



@login_required
def crear_oferta(request):
    if request.method == 'POST':
        form = OfertaTrabajoForm(request.POST)
        if form.is_valid():
            oferta = form.save(commit=False)
            oferta.empleador = request.user
            oferta.save()
            messages.success(request, "Oferta creada correctamente.")
            return redirect('home_empleador')
    else:
        form = OfertaTrabajoForm()
    return render(request, 'crear_oferta.html', {'form': form})

@login_required
def ver_ofertas(request):
    ofertas = OfertaTrabajo.objects.all().order_by('-fecha_publicacion')
    return render(request, 'ver_ofertas.html', {'ofertas': ofertas})

@login_required
def editar_perfil_candidato(request):
    perfil = Perfil.objects.get(user=request.user)
    perfil_candidato, created = PerfilCandidato.objects.get_or_create(perfil=perfil)

    if request.method == 'POST':
        form = PerfilCandidatoForm(request.POST, request.FILES, instance=perfil_candidato)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil actualizado correctamente.")
            return redirect('home_candidato')
    else:
        form = PerfilCandidatoForm(instance=perfil_candidato)

    return render(request, 'editar_perfil_candidato.html', {'form': form, 'usuario': request.user})


@login_required
def postularse(request, oferta_id):
    oferta = get_object_or_404(OfertaTrabajo, id=oferta_id)

    candidato = request.user

    # Evitar doble postulación
    if Postulacion.objects.filter(oferta=oferta, candidato=candidato).exists():
        return redirect('home_candidato')

    # Crear la postulación
    Postulacion.objects.create(oferta=oferta, candidato=candidato)

    # ====== IA: ANALIZAR CV + OFERTA ======

    # Obtener ruta del PDF del CV del candidato
    perfil = PerfilCandidato.objects.filter(user=candidato).first()

    if perfil and perfil.curriculum:  # si tiene PDF
        ruta_pdf = perfil.curriculum.path
        texto_cv = extraer_texto_cv(ruta_pdf)
    else:
        texto_cv = perfil.descripcion if perfil else ""

    # Generar análisis con IA
    analisis = generar_analisis_ia(texto_cv, oferta.descripcion)

    # Guardar análisis en BD
    AnalisisIA.objects.create(
        candidato=candidato,
        oferta=oferta,
        resultado=analisis
    )
    return redirect('home_candidato')


@login_required
def mis_postulaciones(request):
    postulaciones = Postulacion.objects.filter(candidato=request.user).select_related('oferta')
    return render(request, 'mis_postulaciones.html', {'postulaciones': postulaciones})

@login_required
def ver_postulaciones_empleador(request):
    ofertas = OfertaTrabajo.objects.filter(empleador=request.user).prefetch_related('postulaciones__candidato')
    return render(request, 'ver_postulaciones_empleador.html', {'ofertas': ofertas})

@login_required
def ver_perfil_candidato(request, candidato_id):
    candidato = get_object_or_404(User, id=candidato_id)
    perfil = getattr(candidato, 'perfil', None)
    perfil_candidato = getattr(perfil, 'perfil_candidato', None)

    return render(request, 'ver_perfil_candidato.html', {
        'candidato': candidato,
        'perfil': perfil,
        'perfil_candidato': perfil_candidato,
    })
    
@login_required
def contactar_candidato(request, candidato_id):
    candidato = get_object_or_404(User, id=candidato_id)

    if request.method == 'POST':
        contenido = request.POST.get('contenido')
        if contenido.strip():
            Mensaje.objects.create(
                emisor=request.user,
                receptor=candidato,
                contenido=contenido
            )
            messages.success(request, f"Mensaje enviado a {candidato.username}.")
            return redirect('ver_postulaciones_empleador')
        else:
            messages.error(request, "El mensaje no puede estar vacío.")

    return render(request, 'contactar_candidato.html', {'candidato': candidato})

@login_required
def enviar_mensaje(request, candidato_id):
    receptor = get_object_or_404(User, id=candidato_id)

    if request.method == "POST":
        contenido = request.POST.get("contenido")
        if contenido:
            Mensaje.objects.create(
                emisor=request.user,
                receptor=receptor,
                contenido=contenido
            )
        return redirect('ver_conversacion', candidato_id=candidato_id)

    return render(request, 'enviar_mensaje.html', {'receptor': receptor})

def ver_conversacion(request, receptor_id):
    receptor = get_object_or_404(User, id=receptor_id)

    mensajes = Mensaje.objects.filter(
        Q(emisor=request.user, receptor=receptor) | Q(emisor=receptor, receptor=request.user)
    ).order_by('fecha_envio')

    if request.method == 'POST':
        contenido = request.POST.get('contenido')
        if contenido:
            Mensaje.objects.create(
                emisor=request.user,
                receptor=receptor,
                contenido=contenido
            )
            return redirect('ver_conversacion', receptor_id=receptor_id)

    return render(request, 'conversacion.html', {
        'receptor': receptor,
        'mensajes': mensajes
    })


openai.api_key = os.environ.get("OPENAI_API_KEY", "")
def generar_analisis_ia(texto_cv, descripcion_oferta):

    prompt = f"""
    Analiza este CV y esta oferta laboral.

    CV DEL CANDIDATO:
    {texto_cv}

    OFERTA LABORAL:
    {descripcion_oferta}

    Necesito:
    - Fortalezas del candidato para esta oferta.
    - Habilidades faltantes.
    - Recomendaciones de mejora.
    - Porcentaje de encaje (0-100%).
    """

    respuesta = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return respuesta["choices"][0]["message"]["content"]

from PyPDF2 import PdfReader

def extraer_texto_cv(ruta_pdf):
    try:
        reader = PdfReader(ruta_pdf)
        texto = ""
        for page in reader.pages:
            texto += page.extract_text() or ""
        return texto
    except:
        return ""

@login_required
def ver_analisis(request):
    empleador = Empleador.objects.get(user=request.user)

    if request.method == "POST":
        descripcion = request.POST.get("descripcion", "")

        try:
            # 🔥 Llamada a IA
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=f"Analiza la siguiente descripción: {descripcion}"
            )

            texto_ia = response.output[0].content[0].text

        except:
            texto_ia = "No se pudo generar el análisis."

        return render(request, "usuarios/ver_analisis.html", {
            "empleador": empleador,
            "resultado": texto_ia   # ⬅️ Se envía al template
        })

    return render(request, "usuarios/ver_analisis.html")
