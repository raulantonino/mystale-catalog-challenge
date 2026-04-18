from django.contrib import admin

from .models import Creature


@admin.register(Creature)
class CreatureAdmin(admin.ModelAdmin):
    list_display = ('name', 'element', 'threat_level', 'average_stats_display')
    search_fields = ('name', 'field_description')
    list_filter = ('element', 'threat_level')
    ordering = ('name',)
    readonly_fields = ('threat_level',)

    def average_stats_display(self, obj):
        return obj.average_stats

    average_stats_display.short_description = 'promedio'