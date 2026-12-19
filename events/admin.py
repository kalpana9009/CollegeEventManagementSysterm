
from django.contrib import admin
from .models import Event, EventRegistration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'date',
        'time',
        'venue',
        'registration_fee',
        'available_seats',
    )

    search_fields = ('title', 'venue')
    list_filter = ('date', 'venue')


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'event',
        'registered_at',
    )

    search_fields = (
        'student__username',
        'event__title',
    )

    list_filter = ('registered_at',)
