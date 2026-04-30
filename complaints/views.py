from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Complaint, CustomUser
from .forms import CustomUserCreationForm, ComplaintForm
from django.db.models import Count, Q
from django.db.models import Count, Q


class UserRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'complaints/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        return response

class CustomLoginView(LoginView):
    template_name = 'complaints/login.html'
    redirect_authenticated_user = True
    
    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)
        return redirect('dashboard')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):
    user = request.user
    if user.role == 'Admin':
        complaints = Complaint.objects.all().order_by('-created_at')
    else:
        complaints = Complaint.objects.filter(user=user).order_by('-created_at')

    # Status counts
    total_count = complaints.count()
    open_count = complaints.filter(status='Open').count()
    pending_count = complaints.filter(status='Pending').count()
    in_progress_count = complaints.filter(status='In Progress').count()
    resolved_count = complaints.filter(status='Resolved').count()

    context = {
        'complaints': complaints[:5], # Recent 5
        'total_count': total_count,
        'open_count': open_count,
        'pending_count': pending_count,
        'in_progress_count': in_progress_count,
        'resolved_count': resolved_count,
    }
    return render(request, 'complaints/dashboard.html', context)

class ComplaintCreateView(LoginRequiredMixin, CreateView):
    model = Complaint
    form_class = ComplaintForm
    template_name = 'complaints/submit_complaint.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ComplaintListView(LoginRequiredMixin, ListView):
    model = Complaint
    template_name = 'complaints/complaint_list.html'
    context_object_name = 'complaints'

    def get_queryset(self):
        user = self.request.user
        if user.role == 'Admin':
            qs = Complaint.objects.all().order_by('-created_at')
        else:
            qs = Complaint.objects.filter(user=user).order_by('-created_at')
        
        # Filtering
        q = self.request.GET.get('q')
        status = self.request.GET.get('status')
        category = self.request.GET.get('category')
        priority = self.request.GET.get('priority')

        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(complaint_id__icontains=q))
        if status:
            qs = qs.filter(status=status)
        if category:
            qs = qs.filter(category=category)
        if priority:
            qs = qs.filter(priority=priority)
            
        return qs

class ComplaintDetailView(LoginRequiredMixin, DetailView):
    model = Complaint
    template_name = 'complaints/complaint_detail.html'
    context_object_name = 'complaint'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        complaint = self.object
        user = self.request.user

        if user.role == 'Admin':
            # Original text
            context['translated_title'] = complaint.title
            context['translated_description'] = complaint.description
            context['translated_custom_category'] = complaint.custom_category_name
                
        return context

class ComplaintUpdateView(UserPassesTestMixin, UpdateView):
    model = Complaint
    fields = ['status']
    template_name = 'complaints/update_complaint.html'
    success_url = reverse_lazy('complaint_list')

    def test_func(self):
        return self.request.user.role == 'Admin'
