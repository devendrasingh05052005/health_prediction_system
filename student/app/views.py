from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
import joblib
import numpy as np



def welcome(req):
    return render(req, "welcome.html")

def login(req):
    return render(req, "login.html")

def register(request):
    if request.method=='post':
        username=request.POST.get('username')
        if(len(candidate.objects.filter(username=username))):
            userstatus=1
        
        else:
            candidate=candidate()
            candidate.username=request.POST.get['username']
            candidate.password=request.POST.get['password']
            candidate.name=request.POST.get['name']
            candidate.save()
            userstatus=2
    else:
        userstatus=3
    return render(request, 'register.html', {'userstatus':userstatus})


def home(req):
    return render(req, 'home.html')


def ml(req):
    return render(req, "ml.html")


with open("C:\\Users\\jmsin\\Desktop\\project\\student\\health_model.pkl", "rb") as f:
    model = joblib.load(f)

with open("C:\\Users\\jmsin\\Desktop\\project\\student\\scaler_model (1).pkl", "rb") as f:
    scaler = joblib.load(f)


def ml_page(request):
    return render(request, "ml.html")






def result(request):
    if request.method == "POST":
        try:
            # Input values (HTML se same name match hone chahiye)
            gender = int(request.POST.get("gender", 0))
            depressed = int(request.POST.get("depressed", 0))
            pleasure = int(request.POST.get("pleasure", 0))
            sleep = int(request.POST.get("sleep", 0))
            tired = int(request.POST.get("tired", 0))
            meal = int(request.POST.get("meal", 0))
            bad = int(request.POST.get("bad", 0))
            concentration = int(request.POST.get("concentration", 0))
            restless = int(request.POST.get("restless", 0))
            hurt = int(request.POST.get("hurt", 0))
            family = int(request.POST.get("family", 0))
            job = int(request.POST.get("job", 0))
            study_hour = int(request.POST.get("study_hour", 0))
            eg_hour = int(request.POST.get("eg_hour", 0))
            sm_hour = int(request.POST.get("sm_hour", 0))
            ex_hour = int(request.POST.get("ex_hour", 0))
            alcohol = int(request.POST.get("alcohol", 0))
            percentage = float(request.POST.get("percentage", 0))
            education = request.POST.get("education", "graduate")

            # Education encoding
            if education == "school":
                edu_vec = [0, 1, 0]
            elif education == "postgraduate":
                edu_vec = [1, 0, 0]
            else:  # graduate default
                edu_vec = [0, 0, 1]

            # Final feature list
            data = [
                gender, depressed, pleasure, sleep, tired, meal, bad,
                concentration, restless, hurt, family, job,
                study_hour, eg_hour, sm_hour, ex_hour,
                alcohol, percentage
            ] + edu_vec

            # Scale + Predict
            data = scaler.transform([data])
            prediction = model.predict(data)[0]

            return render(request, "result.html", {"prediction": prediction})

        except Exception as e:
            return render(request, "result.html", {"error": str(e)})
    else:
        return render(request, "ml.html")
