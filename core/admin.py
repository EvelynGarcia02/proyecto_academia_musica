from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import (
    Representante, Estudiante, Docente, Instrumento, DocenteInstrumento,
    NivelActual, EstudianteInstrumento, Clase, Inscripcion, Asistencia,
    TipoPago, Pago, PagoDocente, Comunicacion, Periodo
)

class AdminConAcciones(admin.ModelAdmin):
    def acciones(self, obj):
        app_label = obj._meta.app_label
        model_name = obj._meta.model_name
        editar_url = reverse(f'admin:{app_label}_{model_name}_change', args=[obj.id])
        eliminar_url = reverse(f'admin:{app_label}_{model_name}_delete', args=[obj.id])

        return format_html(
            f"""
            <div style="display:flex; gap:6px; justify-content:center;">
                <a href="{editar_url}" title="Editar" style="color:#007bff; text-decoration:none; font-size:18px;">
                    ✏️
                </a>
                <a href="{eliminar_url}" title="Eliminar" style="color:#dc3545; text-decoration:none; font-size:18px;">
                    🗑️
                </a>
            </div>
            """
        )

    acciones.short_description = "Acciones"
    acciones.allow_tags = True

@admin.register(Periodo)
class PeriodoAdmin(AdminConAcciones):
    list_display = ('id', 'nombre', 'fecha_inicio', 'fecha_fin', 'estado', 'acciones')
    list_filter = ('estado',)
    search_fields = ('nombre',)

@admin.register(Representante)
class RepresentanteAdmin(AdminConAcciones):
    list_display = ('id', 'apellidos', 'nombres', 'correo', 'telefono', 'parentesco', 'estado', 'acciones')
    search_fields = ('nombres', 'apellidos', 'correo')


@admin.register(Estudiante)
class EstudianteAdmin(AdminConAcciones):
    list_display = ('id', 'apellidos', 'nombres', 'correo', 'telefono', 'progreso', 'estado', 'acciones')
    list_filter = ('estado',)
    search_fields = ('nombres', 'apellidos', 'correo')


@admin.register(Docente)
class DocenteAdmin(AdminConAcciones):
    list_display = ('id', 'apellidos', 'nombres', 'correo', 'especialidad', 'salario_base', 'estado', 'acciones')
    search_fields = ('nombres', 'apellidos', 'correo')


@admin.register(Instrumento)
class InstrumentoAdmin(AdminConAcciones):
    list_display = ('id', 'nombre', 'descripcion', 'estado', 'acciones')
    search_fields = ('nombre',)


@admin.register(DocenteInstrumento)
class DocenteInstrumentoAdmin(AdminConAcciones):
    list_display = ('id', 'docente', 'instrumento', 'nivel', 'experiencia', 'acciones')
    list_filter = ('nivel',)


@admin.register(NivelActual)
class NivelActualAdmin(AdminConAcciones):
    list_display = ('id', 'nombre', 'descripcion', 'acciones')
    search_fields = ('nombre',)


@admin.register(EstudianteInstrumento)
class EstudianteInstrumentoAdmin(AdminConAcciones):
    list_display = ('id', 'estudiante', 'instrumento', 'nivel_actual', 'fecha_inicio', 'fecha_ultimo_avance', 'acciones')


@admin.register(Clase)
class ClaseAdmin(AdminConAcciones):
    list_display = ('id', 'nombre', 'instrumento', 'docente', 'dia','periodo', 'hora_inicio', 'hora_fin', 'capacidad', 'estado', 'acciones')
    list_filter = ('dia', 'estado')


@admin.register(Inscripcion)
class InscripcionAdmin(AdminConAcciones):
    list_display = ('id','periodo', 'estudiante', 'clase', 'fecha_inscripcion', 'estado', 'acciones')
    list_filter = ('estado',)


@admin.register(Asistencia)
class AsistenciaAdmin(AdminConAcciones):
    list_display = ('id', 'inscripcion', 'fecha', 'presente', 'observacion', 'acciones')
    list_filter = ('presente',)


@admin.register(TipoPago)
class TipoPagoAdmin(AdminConAcciones):
    list_display = ('id', 'nombre', 'descripcion', 'acciones')
    search_fields = ('nombre',)


@admin.register(Pago)
class PagoAdmin(AdminConAcciones):
    list_display = ('id', 'representante', 'inscripcion', 'tipo_pago', 'monto', 'fecha_pago', 'recibo', 'acciones')
    list_filter = ('fecha_pago',)
    search_fields = ('recibo',)


@admin.register(PagoDocente)
class PagoDocenteAdmin(AdminConAcciones):
    list_display = ('id','periodo', 'docente', 'clase', 'monto', 'fecha_pago', 'concepto', 'acciones')
    list_filter = ('periodo',)


@admin.register(Comunicacion)
class ComunicacionAdmin(AdminConAcciones):
    list_display = ('id', 'remitente', 'destinatario', 'asunto', 'tipo', 'fecha_envio', 'leido', 'acciones')
    list_filter = ('tipo', 'leido')
    search_fields = ('asunto', 'remitente', 'destinatario')
