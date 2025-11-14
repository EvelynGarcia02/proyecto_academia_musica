from rest_framework.routers import DefaultRouter
from .views import (
    PeriodoViewSet, EstudianteViewSet, RepresentanteViewSet, DocenteViewSet, InstrumentoViewSet,
    DocenteInstrumentoViewSet, NivelActualViewSet, EstudianteInstrumentoViewSet,
    ClaseViewSet, InscripcionViewSet, AsistenciaViewSet, TipoPagoViewSet,
    PagoViewSet, PagoDocenteViewSet, ComunicacionViewSet
)
from django.urls import path, include

router = DefaultRouter()
router.register(r'periodos', PeriodoViewSet)
router.register(r'estudiantes', EstudianteViewSet)
router.register(r'representantes', RepresentanteViewSet)
router.register(r'docentes', DocenteViewSet)
router.register(r'instrumentos', InstrumentoViewSet)
router.register(r'docenteinstrumentos', DocenteInstrumentoViewSet)
router.register(r'niveles', NivelActualViewSet)
router.register(r'estudianteinstrumentos', EstudianteInstrumentoViewSet)
router.register(r'clases', ClaseViewSet)
router.register(r'inscripciones', InscripcionViewSet)
router.register(r'asistencias', AsistenciaViewSet)
router.register(r'tipopagos', TipoPagoViewSet)
router.register(r'pagos', PagoViewSet)
router.register(r'pagosdocentes', PagoDocenteViewSet)
router.register(r'comunicaciones', ComunicacionViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
