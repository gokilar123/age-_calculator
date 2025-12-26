from django.shortcuts import render
from datetime import date

def agecalci (request):
    age = None

    if request.method == "POST":
        dob = request.POST.get('dob')
        dob = date.fromisoformat(dob)
        today = date.today()

        age = today.year - dob.year
        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1

    return render(request, 'index.html', {'age': age})


# Create your views here.
