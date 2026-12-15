from datetime import date,timedelta
from django.core.management.base import BaseCommand
from jobs.models import JobApplication
class Command(BaseCommand):
    help='Seed demo job applications'
    def handle(self,*args,**options):
        today=date.today()
        data=[
         ('TechNova Ltd','Junior Django Developer','Dhaka','60000','Interview',today-timedelta(days=6),today+timedelta(days=4),'Technical interview scheduled.'),
         ('CloudSoft','Python Developer','Remote','80000','Applied',today-timedelta(days=3),today+timedelta(days=10),'Applied via company website.'),
         ('DataWorks','Backend Developer','Chattogram','75000','Offer',today-timedelta(days=14),today+timedelta(days=2),'Offer letter received, reviewing terms.'),
         ('WebStudio','Full Stack Developer','Dhaka','70000','Accepted',today-timedelta(days=20),today-timedelta(days=5),'Accepted. Joining date confirmed.'),
         ('AppFactory','Software Engineer','Remote','65000','Rejected',today-timedelta(days=18),today-timedelta(days=8),'Rejected after final round.'),
         ('FinEdge','Django Developer','Dhaka','90000','Applied',today-timedelta(days=1),today+timedelta(days=12),'Referral from a former colleague.'),
        ]
        created=0
        for company,pos,loc,sal,status,app,dl,notes in data:
            _,was=JobApplication.objects.get_or_create(company_name=company,position=pos,defaults={'job_location':loc,'salary':sal,'status':status,'application_date':app,'deadline':dl,'notes':notes})
            created+=was
        self.stdout.write(self.style.SUCCESS(f'Seeded demo data ({created} new applications).'))
