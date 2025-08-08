from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator

from .models import Job, JobApplication
from .forms import ApplicationForm, JobForm, SignUpForm


# ------------------ Job Listing ------------------
def job_list(request):
    jobs = Job.objects.all().order_by('-created_at')

    # Search filters
    title = request.GET.get('title')
    location = request.GET.get('location')
    category = request.GET.get('category')

    if title:
        jobs = jobs.filter(title__icontains=title)
    if location:
        jobs = jobs.filter(location__icontains=location)
    if category:
        jobs = jobs.filter(category__icontains=category)

    # Pagination (5 jobs per page)
    paginator = Paginator(jobs, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'jobs/job_list.html', {'page_obj': page_obj})


# ------------------ Apply for Job ------------------
@login_required
def apply_for_job(request, job_id):
    job = get_object_or_404(Job, pk=job_id)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.job = job
            application.save()
            messages.success(request, 'Your application has been submitted!')
            return redirect('job_detail', job_id=job.pk)
    else:
        form = ApplicationForm()

    return render(request, 'jobs/apply.html', {'form': form, 'job': job})


# ------------------ Signup ------------------
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto login after signup
            return redirect('job_list')
    else:
        form = SignUpForm()
    return render(request, 'jobs/signup.html', {'form': form})


# ------------------ My Applications ------------------
@login_required
def my_applications(request):
    # ✅ Updated to use related_name="applications"
    applications = request.user.applications.select_related('job').order_by('-applied_at')
    return render(request, 'jobs/my_applications.html', {'applications': applications})


# ------------------ Logout ------------------
@login_required
def logout_confirm(request):
    if request.method == "POST":
        logout(request)
        return redirect('logout_done')
    return render(request, 'jobs/logout_confirm.html')

def logout_done(request):
    return render(request, 'jobs/logout_done.html')


# ------------------ Employer Dashboard ------------------
@login_required
def employer_dashboard(request):
    if not request.user.is_staff:
        return redirect('job_list')  # Only staff can access

    jobs = Job.objects.filter(posted_by=request.user)
    applications = JobApplication.objects.filter(job__in=jobs)

    return render(request, 'jobs/employer_dashboard.html', {
        'jobs': jobs,
        'applications': applications
    })


# ------------------ View Applications for a Job ------------------
@login_required
def job_applications(request, job_id):
    job = get_object_or_404(Job, id=job_id, posted_by=request.user)
    # ✅ If you give JobApplication.job a related_name="applications", this becomes job.applications
    applications = job.jobapplication_set.select_related('user').order_by('-applied_at')
    return render(request, 'job_applications.html', {
        'job': job,
        'applications': applications
    })


# ------------------ Post a Job ------------------
@staff_member_required
def post_job(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            return redirect('employer_dashboard')
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})


# ------------------ Job Detail ------------------
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'jobs/job_detail.html', {'job': job})
