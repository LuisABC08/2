from django.shortcuts import render, redirect, get_object_or_404
from .models import Proveedor

# Vista de Inicio
def inicio_xbox(request):
    return render(request, "inicio.html")

# --- CRUD PROVEEDOR ---

def agregar_proveedor(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        contacto = request.POST.get("contacto")
        telefono = request.POST.get("telefono")
        email = request.POST.get("email")
        direccion = request.POST.get("direccion")
        # Guardar sin validar
        Proveedor.objects.create(
            nombre=nombre, contacto=contacto, telefono=telefono, 
            email=email, direccion=direccion
        )
        return redirect("ver_proveedores")
    return render(request, "proveedor/agregar_proveedor.html")

def ver_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, "proveedor/ver_proveedores.html", {"proveedores": proveedores})

def actualizar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id_proveedor=id)
    return render(request, "proveedor/actualizar_proveedor.html", {"proveedor": proveedor})

def realizar_actualizacion_proveedor(request, id):
    if request.method == "POST":
        proveedor = get_object_or_404(Proveedor, id_proveedor=id)
        proveedor.nombre = request.POST.get("nombre")
        proveedor.contacto = request.POST.get("contacto")
        proveedor.telefono = request.POST.get("telefono")
        proveedor.email = request.POST.get("email")
        proveedor.direccion = request.POST.get("direccion")
        proveedor.save()
    return redirect("ver_proveedores")

def borrar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id_proveedor=id)
    proveedor.delete()
    return redirect("ver_proveedores")