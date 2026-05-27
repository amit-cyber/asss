from django.contrib import admin
from .models import IngestionBatch, RawRecord, NormalizedRecord

# Register your models here.
admin.site.register(IngestionBatch)
admin.site.register(NormalizedRecord)