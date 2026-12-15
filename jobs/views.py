from django.contrib import messages
from django.db.models import Count
from django.shortcuts import get_object_or_404,redirect,render
from .forms import JobApplicationForm
from .models import JobApplication
def home(request):
    counts={row['status']:row['total'] for row in JobApplication.objects.values('status').annotate(total=Count('id'))}
    context={'total':JobApplication.objects.count(),
      'applied':counts.get('Applied',0),'interview':counts.get('Interview',0),
      'offer':counts.get('Offer',0),'accepted':counts.get('Accepted',0),'rejected':counts.get('Rejected',0),
      'recent':JobApplication.objects.all()[:5]}
    return render(request,'home.html',context)
def job_list(request):
    return render(request,'jobs/list.html',{'applications':JobApplication.objects.all()})
def job_create(request):
    form=JobApplicationForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); messages.success(request,'Job application added successfully.'); return redirect('job-list')
    return render(request,'jobs/create.html',{'form':form})
def job_detail(request,pk):
    return render(request,'jobs/detail.html',{'application':get_object_or_404(JobApplication,pk=pk)})
def job_update(request,pk):
    app=get_object_or_404(JobApplication,pk=pk)
    form=JobApplicationForm(request.POST or None,instance=app)
    if request.method=='POST' and form.is_valid():
        form.save(); messages.success(request,'Job application updated successfully.'); return redirect('job-detail',pk=app.pk)
    return render(request,'jobs/update.html',{'form':form,'application':app})
def job_delete(request,pk):
    app=get_object_or_404(JobApplication,pk=pk)
    if request.method=='POST':
        app.delete(); messages.success(request,'Job application deleted successfully.'); return redirect('job-list')
    return render(request,'jobs/delete.html',{'application':app})
