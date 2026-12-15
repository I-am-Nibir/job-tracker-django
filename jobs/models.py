from django.db import models
from django.urls import reverse
class JobApplication(models.Model):
    class Status(models.TextChoices):
        APPLIED='Applied','Applied'
        INTERVIEW='Interview','Interview'
        OFFER='Offer','Offer'
        ACCEPTED='Accepted','Accepted'
        REJECTED='Rejected','Rejected'
    company_name=models.CharField(max_length=200)
    position=models.CharField(max_length=200)
    job_location=models.CharField(max_length=200,blank=True)
    salary=models.DecimalField(max_digits=12,decimal_places=2,null=True,blank=True)
    status=models.CharField(max_length=20,choices=Status.choices,default=Status.APPLIED)
    application_date=models.DateField()
    deadline=models.DateField(null=True,blank=True)
    notes=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        ordering=['-application_date','-created_at']
    def __str__(self): return f'{self.position} at {self.company_name}'
    def get_absolute_url(self): return reverse('job-detail',args=[self.pk])
