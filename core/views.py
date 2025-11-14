## from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import (
    Periodo, Estudiante, Representante, Docente, Instrumento, DocenteInstrumento,
    NivelActual, EstudianteInstrumento, Clase, Inscripcion, Asistencia,
    TipoPago, Pago, PagoDocente, Comunicacion
)
from .serializers import (
    PeriodoSerializer, EstudianteSerializer, RepresentanteSerializer, DocenteSerializer, InstrumentoSerializer,
    DocenteInstrumentoSerializer, NivelActualSerializer, EstudianteInstrumentoSerializer,
    ClaseSerializer, InscripcionSerializer, AsistenciaSerializer, TipoPagoSerializer,
    PagoSerializer, PagoDocenteSerializer, ComunicacionSerializer
)
from rest_framework.decorators import action
from rest_framework.response import Response

class PeriodoViewSet(ModelViewSet):
    queryset = Periodo.objects.all().order_by('-fecha_inicio')
    serializer_class = PeriodoSerializer
    
class EstudianteViewSet(ModelViewSet):
    queryset = Estudiante.objects.all()
    serializer_class = EstudianteSerializer


class RepresentanteViewSet(ModelViewSet):
    queryset = Representante.objects.all()
    serializer_class = RepresentanteSerializer


class DocenteViewSet(ModelViewSet):
    queryset = Docente.objects.all()
    serializer_class = DocenteSerializer


class InstrumentoViewSet(ModelViewSet):
    queryset = Instrumento.objects.all()
    serializer_class = InstrumentoSerializer


class DocenteInstrumentoViewSet(ModelViewSet):
    queryset = DocenteInstrumento.objects.all()
    serializer_class = DocenteInstrumentoSerializer


class NivelActualViewSet(ModelViewSet):
    queryset = NivelActual.objects.all()
    serializer_class = NivelActualSerializer


class EstudianteInstrumentoViewSet(ModelViewSet):
    queryset = EstudianteInstrumento.objects.all()
    serializer_class = EstudianteInstrumentoSerializer


class ClaseViewSet(ModelViewSet):
    queryset = Clase.objects.all()
    serializer_class = ClaseSerializer


class InscripcionViewSet(ModelViewSet):
    queryset = Inscripcion.objects.all()
    serializer_class = InscripcionSerializer


class AsistenciaViewSet(ModelViewSet):
    queryset = Asistencia.objects.all()
    serializer_class = AsistenciaSerializer


class TipoPagoViewSet(ModelViewSet):
    queryset = TipoPago.objects.all()
    serializer_class = TipoPagoSerializer


class PagoViewSet(ModelViewSet):
    queryset = Pago.objects.all()
    serializer_class = PagoSerializer


class PagoDocenteViewSet(ModelViewSet):
    queryset = PagoDocente.objects.all()
    serializer_class = PagoDocenteSerializer


class ComunicacionViewSet(ModelViewSet):
    queryset = Comunicacion.objects.all().order_by('-fecha_envio')
    serializer_class = ComunicacionSerializer

    @action(detail=False, methods=['get'], url_path='no-leidas/(?P<estudiante_id>[^/.]+)')
    def no_leidas(self, request, estudiante_id=None):
        mensajes = Comunicacion.objects.filter(estudiante_id=estudiante_id, leido=False)
        serializer = self.get_serializer(mensajes, many=True)
        return Response(serializer.data)
