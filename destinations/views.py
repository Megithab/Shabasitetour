from django.shortcuts import render, redirect
from .forms import DestinationForm
from .models import Destination
from django.contrib.auth.decorators import login_required

@login_required
def your_view(request):
    # your code

 def add_destination(request):
    if request.method == 'POST':
        form = DestinationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('destination_list')  # we’ll create this page next
    else:
        form = DestinationForm()
    return render(request, 'destinations/destination_form.html', {'form': form})

def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'destinations/destination_list.html', {'destinations': destinations})
