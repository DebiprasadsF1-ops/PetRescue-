from django.contrib import admin
from .models import User, Pet, Request, Donation


# User Admin

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone_number', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'phone_number')


# Pet Admin

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = (
        'pet_type',
        'breed',
        'status',
        'owner',
        'location',
        'created_at'
    )
    search_fields = ('pet_type', 'breed', 'location')
    list_filter = ('status', 'pet_type')


# Request Admin

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'pet',
        'request_type',
        'phone_number',
        'created_at'
    )
    search_fields = ('user__username', 'pet__pet_type')
    list_filter = ('request_type',)


# Donation Admin

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = (
        'donor_name',
        'email',
        'amount',
        'frequency',
        'status',
        'created_at',
    )

    search_fields = (
        'first_name',
        'last_name',
        'email',
        'phone',
        'payment_id',
        'order_id',
    )

    list_filter = (
        'status',
        'frequency',
        'created_at',
    )

    readonly_fields = (
        'payment_id',
        'order_id',
        'created_at',
    )

    ordering = ('-created_at',)

    def donor_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"

    donor_name.short_description = 'Donor'