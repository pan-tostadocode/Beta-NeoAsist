# Beta-NeoAsist
Sistema de Control de Asistencia mediante Reconocimiento Facial desarrollado con Python y OpenCV. Integración de base de datos MySQL para el registro automatizado de usuarios y gestión de evidencia biométrica.

Sistema inteligente capaz de identificar rostros en tiempo real, validar identidades contra una base de datos local y registrar la asistencia con marcas de tiempo precisas y capturas de seguridad.

---

## **Características**

- Reconocimiento Facial en Tiempo Real: Implementación optimizada con la librería face_recognition para un procesamiento fluido.
- Interfaz Gráfica Intuitiva: Desarrollada con Tkinter, incluyendo logs de eventos en vivo y visualización de cámara.
- Gestión de Base de Datos: Conexión robusta con MySQL para el almacenamiento de registros y perfiles de usuario.
- Control Anti-Spam: Lógica integrada para evitar registros duplicados en lapsos menores a 10 segundos.
- Seguridad y Evidencia: Captura automática de fotografías al momento de la detección para auditoría visual.
- Escalabilidad: Procesamiento de frames reducido a 1/4 para mantener altos FPS sin sacrificar precisión.

---

# **Instalación**
1. Clonar el repositorio:
   bash
   git clone https://github.com/pan-tostadocode/Beta-NeoAsist.git
   cd Beta-NeoAsist

2. Instalar las dependencias necesarias:
   pip install -r requirements.txt

3. Configurar la base de datos:
   Ejecutar el script SQL proporcionado o configurar las credenciales en conection.py.

4. Preparar perfiles:
   Añadir fotos de los usuarios en la carpeta fotos_usuarios/ (formato .jpg o .png con el nombre del usuario como título del archivo).

5. Ejecutar la aplicación:
   python main.py


   ---

*NOTAS*

> Esta es la versión estable y funcional del sistema de asistencia biométrica.
> Código estructurado y comentado para facilitar su mantenimiento o la integración con otros módulos de software.
> El sistema se enfoca en la eficiencia del procesamiento de imágenes y la integridad de los registros en base de datos.

---

bytostacode
