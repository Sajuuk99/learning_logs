from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def register(request):
    '''
    Register a New User
    '''
    if request.method != 'POST':
        # Display Blank Registration Form
        form = UserCreationForm()
    else:
        # Process Completed Form
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log The User In and Redirect to Home
            login(request, new_user)
            return redirect('learning_logs:index')

    # Display Blank or Invalid Form
    context = {'form': form}
    return render(request, 'registration/register.html', context)

# S.S