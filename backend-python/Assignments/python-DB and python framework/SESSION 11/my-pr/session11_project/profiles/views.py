from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import InfluencerProfileForm
from .models import InfluencerProfile


@login_required
def edit_profile(request):
    """
    TASK 3: Profile edit page.
    Lets the logged-in user update their display name, bio, and upload a
    new profile picture -- similar to editing an Instagram profile.

    TASK 5: Also lets them change their phone number, validated to be
    exactly 10 digits by the form/model.
    """
    profile, _created = InfluencerProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = InfluencerProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('edit_profile')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = InfluencerProfileForm(instance=profile)

    return render(request, 'profiles/edit_profile.html', {
        'form': form,
        'profile': profile,
    })


@login_required
def view_profile(request, username=None):
    """
    TASK 4: Displays the uploaded profile picture on the user's profile
    page, falling back to a default image if no picture has been uploaded.
    """
    if username:
        profile = get_object_or_404(InfluencerProfile, user__username=username)
    else:
        profile, _created = InfluencerProfile.objects.get_or_create(user=request.user)

    return render(request, 'profiles/view_profile.html', {'profile': profile})
