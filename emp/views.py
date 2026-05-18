from django.shortcuts import render
from emp.forms import AddempForm
from emp.models import Employees
from django.shortcuts import render,redirect
from django.views import View

class Home(View):
    def get(self,request):
        return render(request, 'home.html')

class Emplist(View):
    def get(self,request):
        e = Employees.objects.all()
        context = {'employees': e}
        return render(request, 'emplist.html', context)

class Addemp(View):
    def get(self,request):
        form_instance = AddempForm()
        context = {'form': form_instance}
        return render(request, 'addemp.html', context)
    def post(self,request):
        form_instance = AddempForm(request.POST, request.FILES)
        if (form_instance.is_valid()):
         form_instance.save()
        return redirect('emplist')


class Detailview(View):
    def get(self, request,i):
        e=Employees.objects.get(id=i)
        context={'employees':e}
        return render(request, 'details.html',context)


class Empdelete(View):
    def get(self, request,i):
        e=Employees.objects.get(id=i)
        e.delete()
        return redirect('emplist')


class Empedit(View):
    def get(self, request,i):
        e=Employees.objects.get(id=i)
        form_instance = AddempForm(instance=e)
        context={'form':form_instance}
        return render(request, 'edit.html',context)

    def post(self, request,i):
        e=Employees.objects.get(id=i)
        form_instance = AddempForm(request.POST,request.FILES,instance=e)
        if(form_instance.is_valid()):
            form_instance.save()
            return redirect('emplist')
