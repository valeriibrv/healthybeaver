import random

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView

from .forms import MealLogForm
from .models import MealLog


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'base/dashboard.html'
    login_url = reverse_lazy('account:login')

    def get_form(self):
        if self.request.method == 'POST':
            return MealLogForm(self.request.POST)
        return MealLogForm()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile = self.request.user.healthy_profile
        context.update({
            'profile': profile,
            'form': kwargs.get('form') or self.get_form(),
            'logs': MealLog.objects.filter(user=self.request.user)[:6],
            'motivation_message': self._random_motivation(profile.current_streak),
        })
        return context

    def post(self, request, *args, **kwargs):
        form = MealLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.save()
            profile = request.user.healthy_profile
            profile.record_meal(log.is_healthy)
            if log.is_healthy:
                messages.success(
                    request,
                    random.choice([
                        'Бобёр доволен: +1 к здоровой энергии!',
                        'Вау! Стрик растёт, продолжай в том же духе.',
                        'Щёлк! Ещё одно здоровое бревно в дамбе успеха.',
                    ]),
                )
            else:
                messages.warning(
                    request,
                    'Бобёр приуныл, но готов помочь начать с чистого листа.',
                )
            return redirect('base:dashboard')

        context = self.get_context_data(form=form)
        return self.render_to_response(context)

    def _random_motivation(self, streak: int) -> str:
        base_messages = [
            'Каждый укус — ещё один плюс твоей энергии.',
            'Бобёр машет лапкой и гордится тобой!',
            'Сделай этот день вкусным и полезным.',
        ]
        if streak >= 10:
            base_messages.append('Стрик десятичного уровня! Твоя сила почти легендарна.')
        elif streak >= 5:
            base_messages.append('Пять здоровых шагов подряд — бобёр в восторге!')
        return random.choice(base_messages)
