from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import SignUpForm, StyledAuthenticationForm


class SignUpView(CreateView):
    template_name = 'account/signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('base:dashboard')

    def form_valid(self, form):
        self.object = form.save()
        login(self.request, self.object)
        messages.success(self.request, 'Добро пожаловать! Бобёр уже хлопает в ладоши.')
        return redirect(self.get_success_url())


class BeaverLoginView(LoginView):
    template_name = 'account/login.html'
    authentication_form = StyledAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        messages.success(self.request, 'Ты вернулся, здоровый герой!')
        return reverse_lazy('base:dashboard')


class BeaverLogoutView(LogoutView):
    next_page = reverse_lazy('account:login')
