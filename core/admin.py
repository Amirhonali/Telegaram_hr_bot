from django.contrib import admin
from core.models import Korzinka, Dept, City, Step, Vacancy, Branch, User, KorzinkaButtons
from django import forms


class StepsAdminForm(forms.ModelForm):
    menu = forms.ChoiceField()

    class Meta:
        model = Step
        fields = "__all__"

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['menu'].choices = [(f.name, f.name) for f in Vacancy._meta.get_fields()[3:]]

class StepAdmin(admin.ModelAdmin):
    form = StepsAdminForm

class VacancyAdmin(admin.ModelAdmin):
    list_display = ['title', 'description']


# Register your models here.
admin.site.register(Step, StepAdmin)
admin.site.register(Dept)
admin.site.register(City)
admin.site.register(Vacancy, VacancyAdmin)
admin.site.register(Branch)
