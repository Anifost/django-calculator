from django.shortcuts import render

def index(request):
    result = None
    if request.method == "POST":
        try:
            num1 = float(request.POST.get("num1", 0))
            num2 = float(request.POST.get("num2", 0))
            op = request.POST.get("operation")
            if op == "add":
                result = num1 + num2
            elif op == "subtract":
                result = num1 - num2
            elif op == "multiply":
                result = num1 * num2
            elif op == "divide":
                result = num1 / num2 if num2 != 0 else "Ошибка: деление на 0"
        except ValueError:
            result = "Ошибка: введено не число"
    return render(request, "calculator/index.html", {"result": result})
