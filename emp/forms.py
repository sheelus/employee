from django import forms


from emp.models import Employees

class AddempForm(forms.ModelForm):
    class Meta:
        model = Employees
        fields='__all__'