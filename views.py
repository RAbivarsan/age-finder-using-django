from django.shortcuts import render

# Create your views here.
def home(request):
    name = None
    age = None
    dob =None
    dob_date = None
    dob_month = None
    year = None

    data ={
        'message':'Django is successfull connected'
        
    }
    if request.method == "POST":
        name = request.POST.get('username')
        dob = request.POST.get('date')
        year = 2026-int(dob[:4])
        dob_month = int(dob[5:7])
        dob_date = int(dob[8:10])
        
        if((dob_month==2 and dob_date> 8)or dob_month>2):
           age = year-1
           print(age)
        else:
            age = year
    
    return render(request,'index.html',{'name':name,'age':age,'message':data['message']})