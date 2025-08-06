from django.shortcuts import render

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from datetime import datetime # Necesario para manejar fechas

from .models import (
    Usuario, Persona, Aprendiz, Instructor, ProgramaFormacion,
    Ficha, Asistencia, Competencia
)
from .serializers import (
    UsuarioSerializer, PersonaSerializer, AprendizSerializer, InstructorSerializer,
    ProgramaFormacionSerializer, FichaSerializer, AsistenciaSerializer, CompetenciaSerializer
)


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class PersonaViewSet(viewsets.ModelViewSet):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer

class AprendizViewSet(viewsets.ModelViewSet):
    queryset = Aprendiz.objects.all()
    serializer_class = AprendizSerializer

class InstructorViewSet(viewsets.ModelViewSet):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer

class ProgramaFormacionViewSet(viewsets.ModelViewSet):
    queryset = ProgramaFormacion.objects.all()
    serializer_class = ProgramaFormacionSerializer

class FichaViewSet(viewsets.ModelViewSet):
    queryset = Ficha.objects.all()
    serializer_class = FichaSerializer

    @action(detail=True, methods=['get'])
    def aprendices(self, request, pk=None):
        try:
            ficha = self.get_object() 
            aprendices_en_ficha = Aprendiz.objects.filter(ficha=ficha) 
            serializer = AprendizSerializer(aprendices_en_ficha, many=True)
            return Response(serializer.data)
        except Ficha.DoesNotExist:
            return Response({"detail": "Ficha no encontrada."}, status=status.HTTP_404_NOT_FOUND)


    @action(detail=True, methods=['get'])
    def instructores(self, request, pk=None):
        try:
            ficha = self.get_object()
            instructores_en_ficha = Instructor.objects.filter(ficha=ficha) 
            serializer = InstructorSerializer(instructores_en_ficha, many=True)
            return Response(serializer.data)
        except Ficha.DoesNotExist:
            return Response({"detail": "Ficha no encontrada."}, status=status.HTTP_404_NOT_FOUND)


class AsistenciaViewSet(viewsets.ModelViewSet):
    queryset = Asistencia.objects.all()
    serializer_class = AsistenciaSerializer

    def create(self, request, *args, **kwargs):
        instructor_id = request.data.get('id_instructor')
        aprendiz_id = request.data.get('id_aprendiz')
        fecha_registro_str = request.data.get('fecha') 
        estado_asistencia = request.data.get('estado') 
        excusa = request.data.get('excusa')
        reporte = request.data.get('reporte')

        if not all([instructor_id, aprendiz_id, fecha_registro_str, estado_asistencia]):
            return Response({"detail": "Faltan datos requeridos (id_instructor, id_aprendiz, fecha, estado)."},
                            status=status.HTTP_400_BAD_REQUEST)
        
        try:
            fecha_registro = datetime.strptime(fecha_registro_str, '%Y-%m-%d').date()
        except ValueError:
            return Response({"detail": "Formato de fecha inválido. Use YYYY-MM-DD."},
                            status=status.HTTP_400_BAD_REQUEST)

        try:
            instructor = Instructor.objects.get(id=instructor_id)
            aprendiz = Aprendiz.objects.get(id=aprendiz_id)
        except (Instructor.DoesNotExist, Aprendiz.DoesNotExist):
            return Response({"detail": "Instructor o Aprendiz no encontrado."}, status=status.HTTP_404_NOT_FOUND)

        if Asistencia.objects.filter(id_aprendiz=aprendiz, fecha=fecha_registro).exists():
            return Response({"detail": "Ya existe un registro de asistencia para este aprendiz en la fecha especificada."},
                            status=status.HTTP_409_CONFLICT)
        
        data_to_save = {
            'id_instructor': instructor.id,
            'id_aprendiz': aprendiz.id,
            'fecha': fecha_registro_str,
            'estado': estado_asistencia,
            'excusa': excusa,
            'reporte': reporte
        }
        serializer = self.get_serializer(data=data_to_save)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

class CompetenciaViewSet(viewsets.ModelViewSet):
    queryset = Competencia.objects.all()
    serializer_class = CompetenciaSerializer

