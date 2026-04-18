from django.contrib import messages
from django.db.models import Case, IntegerField, Value, When
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import CreatureForm
from .models import Creature, ElementChoices, ThreatLevelChoices


class CreatureListView(ListView):
    model = Creature
    template_name = 'creatures/creature_list.html'
    context_object_name = 'creatures'

    def get_queryset(self):
        queryset = Creature.objects.all()

        selected_element = self.request.GET.get('element', '')
        selected_threat_level = self.request.GET.get('threat_level', '')

        if selected_element:
            queryset = queryset.filter(element=selected_element)

        if selected_threat_level:
            queryset = queryset.filter(threat_level=selected_threat_level)

        queryset = queryset.annotate(
            threat_order=Case(
                When(threat_level=ThreatLevelChoices.S, then=Value(5)),
                When(threat_level=ThreatLevelChoices.A, then=Value(4)),
                When(threat_level=ThreatLevelChoices.B, then=Value(3)),
                When(threat_level=ThreatLevelChoices.C, then=Value(2)),
                When(threat_level=ThreatLevelChoices.D, then=Value(1)),
                default=Value(0),
                output_field=IntegerField(),
            )
        ).order_by('-threat_order', 'name')

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['elements'] = ElementChoices.choices
        context['threat_levels'] = ThreatLevelChoices.choices
        context['selected_element'] = self.request.GET.get('element', '')
        context['selected_threat_level'] = self.request.GET.get('threat_level', '')
        return context


class CreatureDetailView(DetailView):
    model = Creature
    template_name = 'creatures/creature_detail.html'
    context_object_name = 'creature'


class CreatureCreateView(CreateView):
    model = Creature
    form_class = CreatureForm
    template_name = 'creatures/creature_form.html'
    success_url = reverse_lazy('creatures:list')

    def form_valid(self, form):
        messages.success(self.request, 'La criatura fue registrada correctamente.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Corrige los errores antes de continuar.')
        return super().form_invalid(form)


class CreatureUpdateView(UpdateView):
    model = Creature
    form_class = CreatureForm
    template_name = 'creatures/creature_form.html'
    success_url = reverse_lazy('creatures:list')

    def form_valid(self, form):
        messages.success(self.request, 'La criatura fue actualizada correctamente.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Corrige los errores antes de continuar.')
        return super().form_invalid(form)


class CreatureDeleteView(DeleteView):
    model = Creature
    template_name = 'creatures/creature_confirm_delete.html'
    success_url = reverse_lazy('creatures:list')
    context_object_name = 'creature'

    def form_valid(self, form):
        messages.success(self.request, 'La criatura fue eliminada correctamente.')
        return super().form_valid(form)