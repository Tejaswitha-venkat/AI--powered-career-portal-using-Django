from django.shortcuts import render, get_object_or_404, redirect
from .models import Job, Resume
from .forms import ResumeUploadForm
from django.http import HttpResponse

def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'portal/job_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'portal/job_detail.html', {'job': job})

def resume_upload(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('ai_recommendations')
    else:
        form = ResumeUploadForm()
    return render(request, 'portal/resume_upload.html', {'form': form})

def ai_recommendations(request):
    # Dummy AI logic for demonstration
    recommended_jobs = Job.objects.order_by('?')[:5]
    return render(request, 'portal/ai_recommendations.html', {'recommended_jobs': recommended_jobs})