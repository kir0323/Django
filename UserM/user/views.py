from django.shortcuts import render,redirect
from .models import Person
from .forms import PersonForm

def home(request):
    people = Person.objects.all
    return render(request, "user/home.html", {"people": people})

def get_user(request, user_id):
    user = Person.objects.get(id= user_id)
    print(f"**** {user}")
    return render(request, "user/user_data.html", {"people": user})


def add_user(request):
    if request.method == "POST":
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = PersonForm()

    return render(request, "user/add_person.html", {"form": form})