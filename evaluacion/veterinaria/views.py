from django.shortcuts import render, redirect
from django.contrib import messages
from veterinaria.forms import RegistroForm

# Create your views here.
def login(request):
    return render(request, 'veterinaria/login.html')

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario registrado correctamente.')
            return redirect('login')  # Cambia 'login' por el nombre de tu url de login
        else:
            messages.error(request, 'Por favor corrige los errores.')
    else:
        form = RegistroForm()
    return render(request, 'veterinaria/registro.html', {'form': form})