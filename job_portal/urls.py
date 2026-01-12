from django.contrib import admin
from django.urls import path
from jobs.views import job_list, job_detail
from applications.views import apply_job
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', job_list, name='job_list'),
    path('job/<int:id>/', job_detail, name='job_detail'),
    path('job/<int:id>/apply/', apply_job, name='apply_job'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
