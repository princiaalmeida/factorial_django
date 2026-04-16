from django.shortcuts import render

def factorial_view(request):
    result = None

    if request.method == "POST":
        number = int(request.POST.get('number'))
        
        fact = 1
        for i in range(1, number + 1):
            fact *= i

        result = fact

    return render(request, 'index.html', {'result': result})
