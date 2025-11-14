from django.db import models

class Periodo(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
    
class Representante(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    edad = models.IntegerField(blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    parentesco = models.CharField(max_length=50)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.apellidos}, {self.nombres}"

class Estudiante(models.Model):
    tiene_representante = models.BooleanField(default=True, help_text="Indica si el estudiante cuenta con un representante")
    representante = models.ForeignKey(
        'Representante',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Solo si el estudiante tiene representante"
    )
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(unique=True, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    edad = models.PositiveIntegerField(blank=True, null=True)
    historial = models.TextField(blank=True, null=True)
    progreso = models.TextField(blank=True, null=True)
    acta = models.FileField(upload_to='actas/', blank=True, null=True)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.apellidos}, {self.nombres}"
    
    def calcular_edad(self):
        from datetime import date
        if self.fecha_nacimiento:
            hoy = date.today()
            return hoy.year - self.fecha_nacimiento.year - (
                (hoy.month, hoy.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day)
            )
        return None

    def save(self, *args, **kwargs):
        if self.fecha_nacimiento:
            self.edad = self.calcular_edad()
        else:
            self.edad = None
        super().save(*args, **kwargs)

class Docente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    edad = models.PositiveIntegerField(blank=True, null=True)
    especialidad = models.CharField(max_length=100)
    salario_base = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.apellidos}, {self.nombres}"
    
    def calcular_edad(self):
        from datetime import date
        if self.fecha_nacimiento:
            hoy = date.today()
            return hoy.year - self.fecha_nacimiento.year - (
                (hoy.month, hoy.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day)
            )
        return None

    def save(self, *args, **kwargs):
        if self.fecha_nacimiento:
            self.edad = self.calcular_edad()
        else:
            self.edad = None
        super().save(*args, **kwargs)


class Instrumento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class DocenteInstrumento(models.Model):
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)
    instrumento = models.ForeignKey(Instrumento, on_delete=models.CASCADE)
    nivel = models.CharField(max_length=50)
    experiencia = models.CharField(max_length=100, blank=True, null=True)


class NivelActual(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class EstudianteInstrumento(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    instrumento = models.ForeignKey(Instrumento, on_delete=models.CASCADE)
    nivel_actual = models.ForeignKey(NivelActual, on_delete=models.SET_NULL, null=True)
    fecha_inicio = models.DateField()
    fecha_ultimo_avance = models.DateField(blank=True, null=True)


class Clase(models.Model):
    periodo = models.ForeignKey(Periodo, on_delete=models.CASCADE)
    instrumento = models.ForeignKey(Instrumento, on_delete=models.CASCADE)
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    dia = models.CharField(max_length=20)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    capacidad = models.IntegerField(default=5)
    sala = models.CharField(max_length=50)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.periodo})"


class Inscripcion(models.Model):
    periodo = models.ForeignKey(Periodo, on_delete=models.CASCADE)
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    clase = models.ForeignKey(Clase, on_delete=models.CASCADE)
    fecha_inscripcion = models.DateField(auto_now_add=True)
    estado = models.BooleanField(default=True)

    def __str__(self):
         return f"{self.estudiante} - {self.clase}"

class Asistencia(models.Model):
    inscripcion = models.ForeignKey(Inscripcion, on_delete=models.CASCADE)
    fecha = models.DateField()
    presente = models.BooleanField(default=False)
    observacion = models.TextField(blank=True, null=True)


class TipoPago(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class Pago(models.Model):
    representante = models.ForeignKey(
        'Representante',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Representante que realiza el pago (si aplica)"
    )
    estudiante = models.ForeignKey(
        'Estudiante',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Estudiante que realiza el pago (si no tiene representante)"
    )
    inscripcion = models.ForeignKey(Inscripcion, on_delete=models.CASCADE)
    tipo_pago = models.ForeignKey(TipoPago, on_delete=models.SET_NULL, null=True)
    monto = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_pago = models.DateField()
    recibo = models.FileField(upload_to='recibos/', blank=True, null=True)
    observacion = models.TextField(blank=True, null=True)

    def __str__(self):
        pagador = self.representante or self.estudiante
        return f"Pago de {pagador} - {self.monto} USD"
    
class PagoDocente(models.Model):
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)
    clase = models.ForeignKey(Clase, on_delete=models.CASCADE)
    periodo = models.ForeignKey(Periodo, on_delete=models.CASCADE)
    monto = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_pago = models.DateField()
    concepto = models.CharField(max_length=100)
    comprobante = models.FileField(upload_to='comprobantes/', blank=True, null=True)


class Comunicacion(models.Model):
    estudiante = models.ForeignKey('Estudiante', on_delete=models.CASCADE)
    representante = models.ForeignKey('Representante', on_delete=models.CASCADE, blank=True, null=True)
    remitente = models.CharField(max_length=100)
    destinatario = models.CharField(max_length=100)
    asunto = models.CharField(max_length=200)
    contenido = models.TextField()
    tipo = models.CharField(max_length=50, default='notificacion')  # aviso, recordatorio, alerta, etc.
    fecha_envio = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)
