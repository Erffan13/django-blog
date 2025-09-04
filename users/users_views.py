from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import UpdateView
from .models import User

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class ProfileView(LoginRequiredMixin, UpdateView):
    model = User
    fields = ['username', 'email', 'profile_picture', 'bio']
    template_name = 'users/profile.html'
    success_url = reverse_lazy('home')

    def get_object(self):
        return self.request.user