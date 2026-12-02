from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from forms import FeedbackForm

def feedback_create_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            target = form.save()
            return redirect('', pk=target.pk)
    else:
        form = FeedbackForm()

    return render(request, '', {'form': form, 'title': 'New feedback'})

