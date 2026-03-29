from django import forms

class Form1(forms.Form):
    email_field = forms.EmailField(label='em')
    password_field = forms.CharField(label='pw', widget=forms.PasswordInput)

class Form2(forms.Form):
    email_field = forms.EmailField(label='em')
    password_field = forms.CharField(label='pw', widget=forms.PasswordInput)
    password_field = forms.CharField(label='cpw', widget=forms.PasswordInput)