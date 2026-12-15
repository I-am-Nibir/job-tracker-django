from django import forms
from .models import JobApplication
class JobApplicationForm(forms.ModelForm):
    class Meta:
        model=JobApplication
        fields=['company_name','position','job_location','salary','status','application_date','deadline','notes']
        widgets={
            'company_name':forms.TextInput(attrs={'class':'form-control','placeholder':'e.g. TechNova Ltd'}),
            'position':forms.TextInput(attrs={'class':'form-control','placeholder':'e.g. Junior Django Developer'}),
            'job_location':forms.TextInput(attrs={'class':'form-control','placeholder':'e.g. Dhaka / Remote'}),
            'salary':forms.NumberInput(attrs={'class':'form-control','step':'0.01','min':'0'}),
            'status':forms.Select(attrs={'class':'form-select'}),
            'application_date':forms.DateInput(attrs={'class':'form-control','type':'date'}),
            'deadline':forms.DateInput(attrs={'class':'form-control','type':'date'}),
            'notes':forms.Textarea(attrs={'class':'form-control','rows':4,'maxlength':'500','placeholder':'Max 500 characters'}),
        }
    def clean_company_name(self):
        v=(self.cleaned_data.get('company_name') or '').strip()
        if not v: raise forms.ValidationError('Company name is required.')
        return v
    def clean_position(self):
        v=(self.cleaned_data.get('position') or '').strip()
        if not v: raise forms.ValidationError('Position is required.')
        return v
    def clean_salary(self):
        v=self.cleaned_data.get('salary')
        if v is not None and v<0: raise forms.ValidationError('Salary cannot be negative.')
        return v
    def clean_notes(self):
        v=self.cleaned_data.get('notes') or ''
        if len(v)>500: raise forms.ValidationError('Notes cannot exceed 500 characters.')
        return v
    def clean(self):
        cleaned=super().clean()
        app=cleaned.get('application_date'); dl=cleaned.get('deadline')
        if app and dl and dl<app:
            self.add_error('deadline','Deadline cannot be earlier than the application date.')
        return cleaned
