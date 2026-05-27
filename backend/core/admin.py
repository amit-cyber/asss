from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Tenant, User, AuditLog

# Register your models here.
admin.site.register(Tenant)
admin.site.register(User, UserAdmin)
admin.site.register(AuditLog)