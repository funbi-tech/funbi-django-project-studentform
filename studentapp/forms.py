from django import forms


class StudentForm(forms.Form):
    fullname = forms.CharField(widget= forms.TextInput(attrs={'class': 'form-control','placeholder': 'Enter Fullname','required': True}))
    email = forms.EmailField(widget= forms.TextInput(attrs={'class': 'form-control','placeholder': 'Enter Email','required': True}))
    age = forms.IntegerField(widget= forms.NumberInput(attrs={'class': 'form-control','placeholder': 'Enter Age','required': True}))
    course = forms.ChoiceField(choices=[
    ("computer-science", "Computer Science"),
    ("business-administration", "Business Administration"),
    ("engineering", "Engineering"),
    ("medicine", "Medicine"),
    ("psychology", "Psychology"),
    ("mathematics", "Mathematics"),
    ("physics", "Physics"),
    ("chemistry", "Chemistry"),
    ("biology", "Biology"),
    ("english-literature", "English Literature"),
    ("history", "History"),
    ("art-design", "Art & Design", )],
 widget=forms.Select(attrs={'class': 'form-control'}))
