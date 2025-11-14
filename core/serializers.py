from rest_framework import serializers
from .models import (
    Estudiante, Representante, Docente, Instrumento, DocenteInstrumento,
    NivelActual, EstudianteInstrumento, Clase, Inscripcion, Asistencia,
    TipoPago, Pago, PagoDocente, Comunicacion, Periodo
)

class PeriodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Periodo
        fields = '__all__'

class RepresentanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Representante
        fields = '__all__'


class EstudianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudiante
        fields = '__all__'


class DocenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Docente
        fields = '__all__'


class InstrumentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instrumento
        fields = '__all__'


class DocenteInstrumentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocenteInstrumento
        fields = '__all__'


class NivelActualSerializer(serializers.ModelSerializer):
    class Meta:
        model = NivelActual
        fields = '__all__'


class EstudianteInstrumentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstudianteInstrumento
        fields = '__all__'


class ClaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clase
        fields = '__all__'


class InscripcionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inscripcion
        fields = '__all__'


class AsistenciaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asistencia
        fields = '__all__'


class TipoPagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoPago
        fields = '__all__'


class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = '__all__'


class PagoDocenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = PagoDocente
        fields = '__all__'


class ComunicacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comunicacion
        fields = '__all__'