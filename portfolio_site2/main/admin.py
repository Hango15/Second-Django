from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Header,
    Main_banner,
    Service,
    Serviceblock,
    About_Section,
    Clients_Section,
    ClientReview,
    Prices_Section,
    Footer,
    Subscriber,
)
admin.site.register(Header)
admin.site.register(Main_banner)
@admin.register(Service)

class SeviceAdmin(admin.ModelAdmin):
    list_display=("Title","Titleblue","lineimg")
admin.site.register(Serviceblock)
admin.site.register(About_Section)
admin.site.register(Clients_Section)
admin.site.register(Prices_Section)
admin.site.register(Footer)

@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_at')
    search_fields = ('email',)

@admin.register(ClientReview)
class ClientReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'rating', 'date', 'order')
    list_filter = ('date', 'rating')
    search_fields = ('name', 'text', 'position', 'user__username')


