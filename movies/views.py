from django.shortcuts import render
from django.http import HttpResponse
def movierelated(request):
    dic={"title":"Now Showing"}
    return render(request,'movies/index.html',dic)