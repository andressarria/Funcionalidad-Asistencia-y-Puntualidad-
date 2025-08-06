# asistencia/apps.py
from django.apps import AppConfig
from django.conf import settings
import os

class AsistenciaConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "asistencia"

    def ready(self):
        # conectar a MongoDB con mongoengine
        # se hace aquí para que la conexión exista cuando arranque Django
        try:
            from mongoengine import connect
            from dotenv import load_dotenv
            load_dotenv()
            MONGODB_URI = os.getenv("MONGODB_URI")
            if MONGODB_URI:
                # connect usando la URI completa
                connect(host=MONGODB_URI)
            else:
                # fallback local
                connect(db="RegistroAsistencia", host="localhost", port=27017)
        except Exception as e:
            # En producción podrías loguear esto
            print("Error conectando a MongoDB:", e)


