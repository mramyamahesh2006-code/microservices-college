from django.contrib import admin
from django.urls import path
from dashboard.views import CollegeSummaryView, Student360View # Check spelling here!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/summary/', CollegeSummaryView.as_view()),
    path('api/student-report/<str:student_id>/', Student360View.as_view()),
]