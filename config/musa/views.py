from django.shortcuts import render

def tela1(request):

    contexto = {
        "titulo": "Salão de Estética",
        "imagens": [
            "musa/img1.png",
            "musa/img2.png",
            "musa/img3 (1).png",
        ]
    }

    return render(request, "musa/tela1.html", contexto)


def tela2(request):
    return render(request, "musa/tela2.html")


def tela3(request):
    return render(request, "musa/tela3.html")