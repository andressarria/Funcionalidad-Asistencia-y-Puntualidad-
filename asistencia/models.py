from django.db import models

ROLES_USUARIO = (
    ('Instructor', 'Instructor'),
    ('Aprendiz', 'Aprendiz'),
    ('Funcionario de Bienestar', 'Funcionario de Bienestar'),
)

GENEROS = (
    ('Femenino', 'Femenino'),
    ('Masculino', 'Masculino'),
)

TIPOS_DOCUMENTO = (
    ('Cedula Ciudadania', 'Cedula Ciudadania'),
    ('Tarjeta de Identidad', 'Tarjeta de Identidad'),
    ('Cedula Extranjeria', 'Cedula Extranjeria'),
    ('PEP', 'PEP'),
    ('Permiso por Proteccion Temporal', 'Permiso por Proteccion Temporal'),
)

ESTRATOS = (
    ('1', '1'), ('2', '2'), ('3', '3'), ('4', '4'), ('5', '5'), ('6', '6'),
)

ESTADOS_RIESGO = (
    ('Bajo', 'Bajo'),
    ('Medio', 'Medio'),
    ('Alto', 'Alto'),
)

TIPOS_PROGRAMA = (
    ('Técnico', 'Técnico'),
    ('Tecnólogo', 'Tecnólogo'),
)

ESTADOS_ASISTENCIA = (
    ('Si', 'Si'), 
    ('No', 'No'), 
    ('Retardo', 'Retardo'), 
)

EXCUSAS = (
    ('Si', 'Si'),
    ('No', 'No'),
)

ES_LIDER = (
    ('Si', 'Si'),
    ('No', 'No'),
)

#Completar las definiciones de los campos

class Usuario(models.Model):
    correo = models.CharField(max_length=60, unique=True, null=False) 
    contraseña = models.CharField(max_length=128, null=False) 
    rol = models.CharField(max_length=30, choices=ROLES_USUARIO, null=False)
    estado = models.BooleanField(default=True)
    
    def __str__(self):
        return self.correo
    
class Persona(models.Model):
    nombres = models.CharField(max_length=30, null=False)
    apellidos = models.CharField(max_length=30, null=False)
    correo_academico = models.CharField(max_length=60, null=False)
    telefono = models.CharField(max_length=20, null=False)
    genero = models.CharField(max_length=10, choices=GENEROS, null=False)
    id_usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, null=False)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"
    
class Aprendiz(models.Model):
    tipo_documento = models.CharField(max_length=30, choices=TIPOS_DOCUMENTO, null=False)
    numero_documento = models.CharField(max_length=20, unique=True, null=False)
    fecha_nacimiento = models.DateField(null=False)
    estrato_socioeconomico = models.CharField(max_length=1, choices=ESTRATOS, null=False)
    estado_riesgo = models.CharField(max_length=10, choices=ESTADOS_RIESGO, default='Bajo')
    estado = models.BooleanField(default=True) 
    id_persona = models.ForeignKey(Persona, on_delete=models.CASCADE, null=False)
    
    def __str__(self):
        return f"{self.nombre_completo} ({self.numero_documento})"
    
    
@property
def nombre_completo(self):
        return f"{self.id_persona.nombres} {self.id_persona.apellidos}"
    
class Instructor(models.Model):
    especialidad = models.CharField(max_length=100, null=False)
    estado = models.BooleanField(default=True)
    id_persona = models.ForeignKey(Persona, on_delete=models.CASCADE, null=False)

    def __str__(self):
        return f"Instructor {self.id_persona.nombres} {self.id_persona.apellidos}"
    
class ProgramaFormacion(models.Model):
    nombre = models.CharField(max_length=100, null=False)
    tipo = models.CharField(max_length=10, choices=TIPOS_PROGRAMA)
    inicio_programa = models.DateField()
    fin_programa = models.DateField()
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
    
class Ficha(models.Model):
    numero_ficha = models.IntegerField(unique=True, null=False)
    id_programa = models.ForeignKey(ProgramaFormacion, on_delete=models.CASCADE, null=False)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return f"Ficha {self.numero_ficha}"
    
class Asistencia(models.Model):
    id_instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, null=False)
    id_aprendiz = models.ForeignKey(Aprendiz, on_delete=models.CASCADE, null=False)
    fecha = models.DateField(null=False)
    estado = models.CharField(max_length=10, choices=ESTADOS_ASISTENCIA, null=False)
    excusa = models.CharField(max_length=2, choices=EXCUSAS, blank=True, null=True) 
    reporte = models.TextField(blank=True, null=True) 
    
        
    class Meta:
    # Para filtrar aprendiz y fecha
        unique_together = ('id_aprendiz', 'fecha')

    def __str__(self):
        return f"Asistencia de {self.id_aprendiz.nombre_completo} el {self.fecha} - {self.estado}"
    
class Competencia(models.Model):
    nombre_competencia = models.CharField(max_length=100, null=False)
    inicio = models.DateField(null=False)
    fin = models.DateField(null=False)
    id_ficha = models.ForeignKey(Ficha, on_delete=models.CASCADE, null=False)
    id_instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, null=False)

    def __str__(self):
        return self.nombre_competencia

    