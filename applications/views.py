from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Application
from jobs.models import Job

@login_required
def apply_job(request, id):
    job = get_object_or_404(Job, id=id)

    if request.method == 'POST':
        resume = request.FILES['resume']
        Application.objects.create(
            applicant=request.user,
            job=job,
            resume=resume
        )
        return redirect('job_list')

    return render(request, 'apply_job.html', {'job': job})
