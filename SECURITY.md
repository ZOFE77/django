# Reporte de Seguridad - CyberLab Incidents

Este documento contiene el análisis de seguridad y las mitigaciones implementadas contra vulnerabilidades en la aplicación.

---

## Security Question 4: Control de Acceso y Mitigación de Vulnerabilidades

### 1. ¿Cómo mitiga el decorador `@login_required` la vulnerabilidad de Control de Acceso Roto (Broken Access Control)?
El decorador `@login_required` actúa como una barrera de control de acceso en el Backend. Intercepta las peticiones HTTP hacia una vista y verifica si el usuario está autenticado. Si un usuario no autenticado intenta acceder a una URL adivinando la ruta, el decorador bloquea la ejecución y lo redirige automáticamente al login (`/accounts/login/`), evitando la exposición de datos sensibles.

### 2. ¿Qué sucedería si un atacante intentara adivinar el ID de un incidente en la URL (por ejemplo, `/incidents/999/edit/`)?
Si no ha iniciado sesión, `@login_required` lo bloqueará. Si inició sesión pero es un "Analista", la validación de rol que pusimos en la vista (`if not request.user.userprofile.is_admin`) lo detendrá devolviendo un error **403 Forbidden**. Si es un Administrador pero el ID no existe, Django lanzará un error **404 Not Found** seguro gracias a `get_object_or_404`, evitando mostrar errores internos de la base de datos.

---

## Security Question 5: Defensa en Profundidad (Frontend vs Backend)

### ¿Por qué NO es suficiente solo ocultar botones en la plantilla HTML? ¿Qué ataque evita la ocultación a nivel de vista (Backend)?
Ocultar elementos visuales en el HTML mediante etiquetas `{% if %}` es solo estética y usabilidad, no seguridad. Un analista o atacante puede inspeccionar el código o enviar una petición HTTP directa (usando Postman, cURL o escribiendo la URL manualmente en el navegador). Si la vista en el Backend no valida el rol, la acción se ejecutaría. Proteger la vista implementa **Defensa en Profundidad** y evita ataques de **Navegación Forzada (Forced Browsing)**.

---

## Security Question 6: Protección contra Fuerza Bruta (Bonus)

### 1. ¿Qué es un ataque de fuerza bruta en un formulario de inicio de sesión y cómo lo mitiga `django-axes`?
Es un intento masivo y automatizado de adivinar credenciales probando miles de contraseñas. `django-axes` lo mitiga monitoreando los intentos fallidos. Al alcanzar el límite configurado (`AXES_FAILURE_LIMIT = 5`), bloquea la dirección IP o el usuario en la base de datos, rechazando peticiones posteriores sin gastar recursos.

### 2. ¿Cuál es la desventaja de establecer `AXES_FAILURE_LIMIT` demasiado bajo?
Si se configura muy bajo (ej. 1 o 2 intentos), se degrada la experiencia del usuario. Cualquier usuario real que cometa un error de tipeo al ingresar su clave quedará bloqueado de inmediato, saturando al equipo de soporte.

### 3. Nombre otro método para proteger un inicio de sesión.
Implementar Autenticación de Múltiples Factores (MFA / 2FA) con códigos temporales en el celular, o añadir un CAPTCHA para frenar scripts automatizados.