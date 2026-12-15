import io
from contextlib import redirect_stdout
from datetime import date,timedelta
from django.test import TestCase
from django.urls import reverse
from .forms import JobApplicationForm
from .models import JobApplication
def make(**kw):
    d=dict(company_name='TechNova',position='Django Developer',job_location='Dhaka',salary='60000',status='Applied',application_date=date.today(),deadline=date.today()+timedelta(days=7),notes='ok')
    d.update(kw); return JobApplication.objects.create(**d)
class CRUDTests(TestCase):
    def test_create_and_list(self):
        r=self.client.post(reverse('job-create'),{'company_name':'Acme','position':'Dev','job_location':'Remote','salary':'50000','status':'Applied','application_date':str(date.today()),'deadline':str(date.today()+timedelta(days=3)),'notes':'hi'})
        self.assertEqual(r.status_code,302); self.assertEqual(JobApplication.objects.count(),1)
        r=self.client.get(reverse('job-list')); self.assertContains(r,'Acme')
    def test_detail_update_delete(self):
        a=make(); self.assertContains(self.client.get(reverse('job-detail',args=[a.pk])),'TechNova')
        r=self.client.post(reverse('job-update',args=[a.pk]),{'company_name':'TechNova','position':'Senior Dev','job_location':'Dhaka','salary':'90000','status':'Interview','application_date':str(a.application_date),'deadline':str(a.deadline),'notes':'updated'})
        self.assertEqual(r.status_code,302); a.refresh_from_db(); self.assertEqual(a.position,'Senior Dev'); self.assertEqual(a.status,'Interview')
        self.assertContains(self.client.get(reverse('job-delete',args=[a.pk])),'Are you sure')
        self.client.post(reverse('job-delete',args=[a.pk])); self.assertEqual(JobApplication.objects.count(),0)
    def test_success_messages(self):
        r=self.client.post(reverse('job-create'),{'company_name':'Acme','position':'Dev','status':'Applied','application_date':str(date.today())},follow=True)
        self.assertContains(r,'added successfully')
class ValidationTests(TestCase):
    def base(self,**kw):
        d={'company_name':'Acme','position':'Dev','job_location':'Dhaka','salary':'100','status':'Applied','application_date':str(date.today()),'deadline':str(date.today()+timedelta(days=1)),'notes':'ok'}; d.update(kw); return d
    def test_company_position_required(self):
        f=JobApplicationForm(data=self.base(company_name='',position='')); self.assertFalse(f.is_valid())
        self.assertIn('company_name',f.errors); self.assertIn('position',f.errors)
    def test_negative_salary(self):
        f=JobApplicationForm(data=self.base(salary='-5')); self.assertFalse(f.is_valid()); self.assertIn('salary',f.errors)
    def test_deadline_before_application(self):
        f=JobApplicationForm(data=self.base(deadline=str(date.today()-timedelta(days=1))))
        self.assertFalse(f.is_valid()); self.assertIn('deadline',f.errors)
    def test_notes_too_long(self):
        f=JobApplicationForm(data=self.base(notes='x'*501)); self.assertFalse(f.is_valid()); self.assertIn('notes',f.errors)
    def test_errors_shown_below_fields(self):
        r=self.client.post(reverse('job-create'),self.base(salary='-1'))
        self.assertContains(r,'Salary cannot be negative')
class DashboardMiddlewareTests(TestCase):
    def test_dashboard_counts(self):
        make(status='Applied'); make(company_name='B',status='Interview'); make(company_name='C',status='Accepted')
        r=self.client.get(reverse('home'))
        self.assertEqual(r.context['total'],3); self.assertEqual(r.context['applied'],1)
        self.assertEqual(r.context['interview'],1); self.assertEqual(r.context['accepted'],1)
        self.assertEqual(r.context['offer'],0); self.assertEqual(r.context['rejected'],0)
    def test_middleware_logs_request(self):
        buf=io.StringIO()
        with redirect_stdout(buf): self.client.get(reverse('job-list'))
        out=buf.getvalue(); self.assertIn('Method : GET',out); self.assertIn('Path : /jobs/',out); self.assertIn('Time :',out)
