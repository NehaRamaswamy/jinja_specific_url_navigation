from django.shortcuts import render

# Create your views here.
def Teachers(request):
    return render(request,'Teachers.html')