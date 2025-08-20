import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_secret_key'  # Ya lo tienes, es requerido para sesiones y forms seguros
    SQLALCHEMY_DATABASE_URI = 'sqlite:///glossary.db'  # Ya lo tienes, ajusta si usas otra DB
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Ya lo tienes, optimiza rendimiento
    LANGUAGES = ['es', 'en', 'fr', 'br']  # Cambié 'pt_br' a 'br' para consistencia con tu código (en get_locale mapeas 'br' a 'pt_BR')
    BABEL_DEFAULT_LOCALE = 'es'  # Ya lo tienes, default a español
    BABEL_TRANSLATION_DIRECTORIES = 'translations'  # Agregar esto: Directorio para archivos de traducción de Babel (crea la carpeta si no existe)
    JSON_AS_ASCII = False  # Agregar esto: Evita escapar caracteres no ASCII en respuestas JSON (útil para APIs o datos con acentos)