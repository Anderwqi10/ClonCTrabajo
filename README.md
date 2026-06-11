#  ClonCTrabajo - Plataforma de Empleo

Aplicación web desarrollada con Django que conecta candidatos y empleadores mediante la publicación de ofertas laborales, gestión de postulaciones y análisis de perfiles utilizando inteligencia artificial.

---

##  Descripción

ClonCTrabajo es una plataforma de empleo que permite a las empresas publicar vacantes y a los candidatos crear perfiles profesionales para postularse a diferentes oportunidades laborales.

El sistema incorpora funcionalidades de autenticación, gestión de usuarios por roles, carga de currículums, mensajería entre candidatos y empleadores, seguimiento de postulaciones y análisis de información mediante inteligencia artificial para apoyar los procesos de selección.

---

##  Características

* Registro e inicio de sesión de usuarios.
* Gestión de perfiles de candidatos.
* Gestión de empleadores.
* Publicación de ofertas laborales.
* Postulación a vacantes.
* Carga de hojas de vida en PDF.
* Mensajería entre candidatos y empleadores.
* Seguimiento de postulaciones.
* Sistema de roles (Administrador, Empleador y Candidato).
* Análisis de perfiles mediante inteligencia artificial.
* Paneles personalizados según el tipo de usuario.

---

##  Tecnologías Utilizadas

* Python
* Django
* SQLite
* HTML5
* CSS3
* JavaScript
* Bootstrap
* PyPDF2
* OpenAI API

---

##  Arquitectura General

```text
Usuario
   │
   ▼
Interfaz Web
   │
   ▼
Django
   │
   ├── Gestión de Usuarios
   ├── Gestión de Ofertas
   ├── Gestión de Postulaciones
   ├── Mensajería
   ├── Gestión de Currículums
   └── Análisis IA
   │
   ▼
Base de Datos SQLite
```

---

##  Estructura del Proyecto

```text
ClonCTrabajo-main/
│
└── user/
    │
    ├── manage.py
    ├── requirements.txt
    ├── Dockerfile
    ├── docker-compose.yml
    │
    ├── one/
    │   ├── models.py
    │   ├── views.py
    │   ├── forms.py
    │   ├── urls.py
    │   └── migrations/
    │
    ├── templates/
    ├── static/
    │
    └── user/
        ├── settings.py
        ├── urls.py
        └── wsgi.py
```

---

##  Funcionalidades Principales

### Gestión de Usuarios

Permite registrar usuarios y asignar roles específicos dentro de la plataforma.

### Gestión de Candidatos

Los candidatos pueden completar su perfil profesional, cargar su currículum y postularse a ofertas laborales.

### Gestión de Empleadores

Los empleadores pueden publicar ofertas de trabajo, revisar postulaciones y contactar candidatos.

### Publicación de Ofertas

Permite crear y administrar vacantes con información como salario, ubicación, modalidad y descripción del cargo.

### Postulaciones

Los candidatos pueden aplicar a las ofertas disponibles y realizar seguimiento a sus postulaciones.

### Mensajería

Facilita la comunicación entre empleadores y candidatos dentro de la plataforma.

### Análisis con Inteligencia Artificial

La plataforma incorpora herramientas de análisis para evaluar información relacionada con los perfiles y currículums de los candidatos.

---

##  Modelo de Datos

### Perfil

* Usuario.
* Rol.
* Empresa.
* Teléfono.
* Ciudad.

### Oferta de Trabajo

* Empleador.
* Título.
* Descripción.
* Salario.
* Ubicación.
* Modalidad.
* Fecha de publicación.

### Postulación

* Candidato.
* Oferta laboral.
* Fecha de postulación.
* Estado de notificación.

### Perfil de Candidato

* Descripción profesional.
* Experiencia.
* Ubicación.
* Disponibilidad.
* Currículum.

### Mensajes

* Emisor.
* Receptor.
* Contenido.
* Fecha de envío.

---

##  Variables de Entorno

Se recomienda utilizar un archivo `.env` para proteger la información sensible.

### Ejemplo de configuración

```env
SECRET_KEY=tu_clave_secreta
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
OPENAI_API_KEY=tu_api_key
```

| Variable         | Descripción                                                    |
| ---------------- | -------------------------------------------------------------- |
| `SECRET_KEY`     | Clave de seguridad utilizada por Django.                       |
| `DEBUG`          | Activa o desactiva el modo de desarrollo.                      |
| `DATABASE_URL`   | Configuración de la base de datos.                             |
| `OPENAI_API_KEY` | Clave utilizada para las funciones de inteligencia artificial. |

---

##  Integración con API

El sistema utiliza la API de OpenAI para realizar análisis relacionados con los perfiles y currículums cargados por los candidatos.

| Servicio   | Uso                                                      |
| ---------- | -------------------------------------------------------- |
| OpenAI API | Análisis de información y apoyo a procesos de selección. |

---

##  Requisitos Previos

* Python 3.10 o superior.
* Pip instalado.
* Entorno virtual (recomendado).
* Cuenta con acceso a OpenAI (si se utilizarán funciones de IA).

---

##  Dependencias

Instalar las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

Dependencias principales:

* Django
* PyPDF2
* OpenAI

---

##  Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/usuario/ClonCTrabajo.git
```

### 2. Acceder al proyecto

```bash
cd ClonCTrabajo-main/user
```

### 3. Crear entorno virtual

```bash
python -m venv venv
```

### 4. Activar entorno virtual

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar migraciones

```bash
python manage.py migrate
```

### 7. Iniciar servidor

```bash
python manage.py runserver
```

### 8. Acceder a la aplicación

```text
http://127.0.0.1:8000/
```

---

##  Licencia

Proyecto académico y educativo.
