from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado
from django.contrib import messages

# Función para la página de inicio
def inicio_Soriana(request):
    return render(request, 'inicio.html')

# Función para agregar un nuevo empleado
def agregar_Empleado(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        fecha_contratacion = request.POST.get('fecha_contratacion')
        puesto = request.POST.get('puesto')
        salario = request.POST.get('salario')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')

        try:
            Empleado.objects.create(
                nombre=nombre,
                apellido=apellido,
                fecha_contratacion=fecha_contratacion,
                puesto=puesto,
                salario=salario,
                email=email,
                telefono=telefono
            )
            messages.success(request, '¡Empleado agregado exitosamente!')
            return redirect('ver_empleados')
        except Exception as e:
            messages.error(request, f'Error al agregar empleado: {e}')
            return render(request, 'Empleados/agregar_empleados.html')
    return render(request, 'Empleados/agregar_empleados.html')

# Función para ver todos los empleados
def ver_Empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'Empleados/ver_empleados.html', {'empleados': empleados})

# Función para mostrar el formulario de actualización de un empleado
def actualizar_Empleado(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    return render(request, 'Empleados/actualizar_empleados.html', {'empleado': empleado})

# Función para realizar la actualización de un empleado
def realizar_actualizacion_Empleado(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.nombre = request.POST.get('nombre')
        empleado.apellido = request.POST.get('apellido')
        empleado.fecha_contratacion = request.POST.get('fecha_contratacion')
        empleado.puesto = request.POST.get('puesto')
        empleado.salario = request.POST.get('salario')
        empleado.email = request.POST.get('email')
        empleado.telefono = request.POST.get('telefono')
        try:
            empleado.save()
            messages.success(request, '¡Empleado actualizado exitosamente!')
            return redirect('ver_empleados')
        except Exception as e:
            messages.error(request, f'Error al actualizar empleado: {e}')
    return render(request, 'Empleados/actualizar_empleados.html', {'empleado': empleado})

# Función para borrar un empleado
def borrar_Empleado(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        messages.success(request, '¡Empleado eliminado exitosamente!')
        return redirect('ver_empleados')
    return render(request, 'Empleados/borrar_empleados.html', {'empleado': empleado})
# ... (Código existente de imports y funciones para Empleados) ...

from .models import Empleado, Cliente # Asegúrate de importar Cliente

# ==========================================
# VISTAS PARA CLIENTE
# ==========================================

# Función para ver todos los clientes
def ver_Clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'Clientes/ver_clientes.html', {'clientes': clientes})

# Función para agregar un nuevo cliente
def agregar_Cliente(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        # fecha_registro se auto_now_add=True, no se necesita desde el formulario
        direccion = request.POST.get('direccion')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')
        observaciones = request.POST.get('observaciones')

        try:
            Cliente.objects.create(
                nombre=nombre,
                apellido=apellido,
                direccion=direccion,
                email=email,
                telefono=telefono,
                observaciones=observaciones
            )
            messages.success(request, '¡Cliente agregado exitosamente!')
            return redirect('ver_clientes')
        except Exception as e:
            messages.error(request, f'Error al agregar cliente: {e}')
            return render(request, 'Clientes/agregar_cliente.html')
    return render(request, 'Clientes/agregar_cliente.html')

# Función para mostrar el formulario de actualización de un cliente
def actualizar_Cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    return render(request, 'Clientes/actualizar_cliente.html', {'cliente': cliente})

# Función para realizar la actualización de un cliente
def realizar_actualizacion_Cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.direccion = request.POST.get('direccion')
        cliente.email = request.POST.get('email')
        cliente.telefono = request.POST.get('telefono')
        cliente.observaciones = request.POST.get('observaciones')
        try:
            cliente.save()
            messages.success(request, '¡Cliente actualizado exitosamente!')
            return redirect('ver_clientes')
        except Exception as e:
            messages.error(request, f'Error al actualizar cliente: {e}')
    return render(request, 'Clientes/actualizar_cliente.html', {'cliente': cliente})

# Función para borrar un cliente
def borrar_Cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, '¡Cliente eliminado exitosamente!')
        return redirect('ver_clientes')
    return render(request, 'Clientes/borrar_cliente.html', {'cliente': cliente})

# ... (Código existente de imports y funciones para Empleados y Clientes) ...

from .models import Empleado, Cliente, Venta # Asegúrate de importar Venta

# ==========================================
# VISTAS PARA VENTA
# ==========================================

# Función para ver todas las ventas
def ver_Ventas(request):
    ventas = Venta.objects.all().order_by('-fecha_venta')
    return render(request, 'Ventas/ver_ventas.html', {'ventas': ventas})

# Función para agregar una nueva venta
def agregar_Venta(request):
    empleados = Empleado.objects.all().order_by('nombre')
    clientes = Cliente.objects.all().order_by('nombre')

    if request.method == 'POST':
        empleado_id = request.POST.get('empleado')
        clientes_ids = request.POST.getlist('clientes') # Obtener una lista de IDs
        monto_total = request.POST.get('monto_total')
        descripcion = request.POST.get('descripcion')
        metodo_pago = request.POST.get('metodo_pago')
        descuento = request.POST.get('descuento', 0.00) # Valor por defecto si no se envía
        estado_venta = request.POST.get('estado_venta')

        try:
            empleado_obj = get_object_or_404(Empleado, pk=empleado_id)
            
            venta = Venta.objects.create(
                empleado=empleado_obj,
                monto_total=monto_total,
                descripcion=descripcion,
                metodo_pago=metodo_pago,
                descuento=descuento,
                estado_venta=estado_venta
            )
            # Asignar clientes (relación ManyToMany)
            if clientes_ids:
                venta.clientes.set(clientes_ids) # Asigna la lista de clientes a la venta
            
            messages.success(request, '¡Venta agregada exitosamente!')
            return redirect('ver_ventas')
        except Exception as e:
            messages.error(request, f'Error al agregar venta: {e}')
            return render(request, 'Ventas/agregar_ventas.html', {
                'empleados': empleados,
                'clientes': clientes,
            })
    return render(request, 'Ventas/agregar_ventas.html', {
        'empleados': empleados,
        'clientes': clientes,
    })

# Función para mostrar el formulario de actualización de una venta
def actualizar_Venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    empleados = Empleado.objects.all().order_by('nombre')
    clientes = Cliente.objects.all().order_by('nombre')
    
    # IDs de los clientes ya asociados a esta venta
    clientes_seleccionados_ids = venta.clientes.values_list('id', flat=True)

    return render(request, 'Ventas/actualizar_ventas.html', {
        'venta': venta,
        'empleados': empleados,
        'clientes': clientes,
        'clientes_seleccionados_ids': list(clientes_seleccionados_ids)
    })

# Función para realizar la actualización de una venta
def realizar_actualizacion_Venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    empleados = Empleado.objects.all().order_by('nombre')
    clientes = Cliente.objects.all().order_by('nombre')

    if request.method == 'POST':
        empleado_id = request.POST.get('empleado')
        clientes_ids = request.POST.getlist('clientes')
        monto_total = request.POST.get('monto_total')
        descripcion = request.POST.get('descripcion')
        metodo_pago = request.POST.get('metodo_pago')
        descuento = request.POST.get('descuento', 0.00)
        estado_venta = request.POST.get('estado_venta')

        try:
            empleado_obj = get_object_or_404(Empleado, pk=empleado_id)
            
            venta.empleado = empleado_obj
            venta.monto_total = monto_total
            venta.descripcion = descripcion
            venta.metodo_pago = metodo_pago
            venta.descuento = descuento
            venta.estado_venta = estado_venta
            venta.save()

            # Actualizar clientes (relación ManyToMany)
            if clientes_ids:
                venta.clientes.set(clientes_ids)
            else:
                venta.clientes.clear() # Si no se selecciona ninguno, limpiar
            
            messages.success(request, '¡Venta actualizada exitosamente!')
            return redirect('ver_ventas')
        except Exception as e:
            messages.error(request, f'Error al actualizar venta: {e}')
            return render(request, 'Ventas/actualizar_ventas.html', {
                'venta': venta,
                'empleados': empleados,
                'clientes': clientes,
                'clientes_seleccionados_ids': [int(x) for x in clientes_ids] # Para mantener seleccionados en caso de error
            })
    return render(request, 'Ventas/actualizar_ventas.html', {
        'venta': venta,
        'empleados': empleados,
        'clientes': clientes,
        'clientes_seleccionados_ids': list(venta.clientes.values_list('id', flat=True))
    })

# Función para borrar una venta
def borrar_Venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    if request.method == 'POST':
        venta.delete()
        messages.success(request, '¡Venta eliminada exitosamente!')
        return redirect('ver_ventas')
    return render(request, 'Ventas/borrar_ventas.html', {'venta': venta})