from django.shortcuts import render

def AAA(request):
    return render(request, 'main.html', )

def main2(request):
    return render(request, 'main2.html')

def main3(request):
    return render(request, 'main3.html')

def main4(request):
    return render(request, 'main4.html')