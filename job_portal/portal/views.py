

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, "home.html")

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! You can now log in.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

@login_required
def job_list(request):
    jobs = [
        {"id": 1, "title": "Software Developer"},
        {"id": 2, "title": "Data Analyst"},
    ]
    return render(request, "jobs.html", {"jobs": jobs})

@login_required
def apply_job(request, job_id):
    # Example: pretend applying logic
    messages.success(request, f"You have successfully applied for job ID {job_id}!")
    return redirect("job_list")
