from django.shortcuts import render

# Create your views here.
def home(request):
    d = {
        'author' : 'Rahim',
         'age' :1,
         'lst': ['python','is','best'],
         'courses': [
             {'id' : 1,'name':'python','fee':'5000'},
             {'id' : 2,'name': 'ML','fee':1000},
             {'id':3,'name':'C','fee':5000}]
    }
    return render(request,'home.html',d)