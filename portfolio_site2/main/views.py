from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignUpForm, ClientReviewForm, SubscribeForm
from .models import (
    Header,
    Main_banner,
    Service,
    Serviceblock,
    About_Section,
    Clients_Section,
    ClientReview,
    Prices_Section,
    Footer,
    Subscriber
)

# helper to avoid repeating
def get_index_context(request):
    return {
        "siteheader": Header.objects.first(),
        "mainbanner": Main_banner.objects.first(),
        "services": Service.objects.first(),
        "serviceblocks": Serviceblock.objects.first(),
        "aboutsec": About_Section.objects.first(),
        "clients_section": Clients_Section.objects.first(),
        "reviews": ClientReview.objects.all(),
        "prices_section": Prices_Section.objects.first(),
        "footer": Footer.objects.first(),
        "subscribe_form": SubscribeForm(),
        "review_form": ClientReviewForm() if request.user.is_authenticated else None,
        "signup_form": SignUpForm(),
    }

def index(request):
    return render(request, "index.html", get_index_context(request))

def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, "Account created — you are now logged in.")
            return redirect('index')
        else:
            ctx = get_index_context(request)
            ctx["signup_form"] = form  # return errors
            return render(request, "index.html", ctx)
    return redirect('index')

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, "Logged in.")
            next_url = request.POST.get('next') or request.GET.get('next') or 'index'
            return redirect(next_url)
        else:
            ctx = get_index_context(request)
            ctx['login_form'] = form
            ctx['open_login_modal'] = True
            return render(request, "index.html", ctx)
    return redirect('index')

def logout_view(request):
    if request.method == "POST":
        auth_logout(request)
        messages.info(request, "You have been logged out.")
        return redirect("index")
    return redirect("index")

def subscribe_view(request):
    if request.method == 'POST':
        form = SubscribeForm(request.POST)
        if form.is_valid():
            sub, created = Subscriber.objects.get_or_create(email=form.cleaned_data['email'])
            if created:
                messages.success(request, "Thanks for subscribing!")
            else:
                messages.info(request, "You're already subscribed.")
        else:
            messages.error(request, "Please enter a valid email.")
    return redirect('index')

@login_required
def add_review_view(request):
    if request.method == 'POST':
        form = ClientReviewForm(request.POST, request.FILES)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.name = (request.user.get_full_name() or request.user.username)
            review.save()
            messages.success(request, "Thanks — your review was posted.")
            return redirect('index')
        else:
            ctx = get_index_context(request)
            ctx['review_form'] = form
            ctx['open_clients_tab'] = True
            return render(request, "index.html", ctx)
    return redirect('index')
