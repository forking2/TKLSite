from django.contrib import admin
from django.shortcuts import get_list_or_404, render

from TKLSite.feedback.models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name','email','theme','content', 'phoneNumber')
    @admin.action(description="Check all feedbacks")
    def get_all_feedbacks(self, request):
        feedbacks = get_list_or_404(Feedback)
        logs = feedbacks.logs.all()[:20]
        return render(request, '',
                      {'feedbacks': feedbacks, 'logs': logs})

