# pages/views.py

from django.shortcuts import render

# --- View da Home Page (JÁ EXISTIA) ---
def home_page_view(request):
    meu_contexto = {
        'nome_do_usuario': 'Aluno Dedicado',
        'idade': 99,
        'linguagem_preferida': 'Python (e Django!)'
    }
    return render(request, 'home.html', meu_contexto)


# --- A NOSSA NOVA VIEW (Verifica se esta parte existe) ---
def about_page_view(request): 
    # ↑↑↑ O NOME TEM DE ESTAR EXATO ↑↑↑
    return render(request, 'about.html')