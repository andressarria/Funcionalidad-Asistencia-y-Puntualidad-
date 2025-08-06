from rest_framework import serializers
from .models import (
    Usuario, Persona, Aprendiz, Instructor, ProgramaFormacion,
    Ficha, Asistencia, Competencia
)
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__' # Incluye todos los campos del modelo

class PersonaSerializer(serializers.ModelSerializer):
    id_usuario = UsuarioSerializer(read_only=True)
    id_usuario_id = serializers.PrimaryKeyRelatedField(queryset=Usuario.objects.all(), source='id_usuario', write_only=True)

    class Meta:
        model = Persona
        fields = '__all__'

class AprendizSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.CharField(source='id_persona.nombres', read_only=True)
    apellidos_completo = serializers.CharField(source='id_persona.apellidos', read_only=True)
    
    class Meta:
        model = Aprendiz
        fields = '__all__'

class InstructorSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.CharField(source='id_persona.nombres', read_only=True)
    apellidos_completo = serializers.CharField(source='id_persona.apellidos', read_only=True)

    class Meta:
        model = Instructor
        fields = '__all__'

class ProgramaFormacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgramaFormacion
        fields = '__all__'

class FichaSerializer(serializers.ModelSerializer):
    nombre_programa = serializers.CharField(source='id_programa.nombre', read_only=True)

    class Meta:
        model = Ficha
        fields = '__all__'

class AsistenciaSerializer(serializers.ModelSerializer):
    aprendiz_nombre = serializers.CharField(source='id_aprendiz.nombre_completo', read_only=True) # Usa la propiedad @property del modelo Aprendiz
    aprendiz_documento = serializers.CharField(source='id_aprendiz.numero_documento', read_only=True)
    instructor_nombre = serializers.CharField(source='id_instructor.id_persona.nombres', read_only=True)

    class Meta:
        model = Asistencia
        fields = '__all__'
        extra_kwargs = {
            'id_aprendiz': {'write_only': True},
            'id_instructor': {'write_only': True},
        }

class CompetenciaSerializer(serializers.ModelSerializer):
    ficha_numero = serializers.IntegerField(source='id_ficha.numero_ficha', read_only=True)
    instructor_nombre = serializers.CharField(source='id_instructor.id_persona.nombres', read_only=True)
    class Meta:
        model = Competencia
        fields = '__all__'
