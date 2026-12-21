from django.contrib import messages
from django.db.models import Q
from django.shortcuts import redirect, render

from .forms import Reservationform, Reservationpageform
from .models import Category, MenuItem


def _menu_context(query=""):
    """Build menu data and optionally filter it using a visitor's search term."""
    menu_items = MenuItem.objects.filter(is_available=True).select_related("category")
    if query:
        menu_items = menu_items.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(category__name__icontains=query)
        )
    return {
        "menu_items": menu_items,
        "categories": Category.objects.all(),
        "search_query": query,
    }


def home_page(request):
    if request.method == "POST":
        form = Reservationform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your reservation has been made successfully!")
            return redirect("index")
        messages.error(request, "Please correct the errors below and try again.")
    else:
        form = Reservationform()

    context = _menu_context()
    context["form"] = form
    return render(request, "index.html", context)


def about_page(request):
    return render(request, "about.html")


def menu_page(request):
    query = request.GET.get("q", "").strip()
    return render(request, "menu.html", _menu_context(query))


def reservation_page(request):
    if request.method == "POST":
        form = Reservationpageform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your reservation has been made successfully!")
            return redirect("index")
        messages.error(request, "Please correct the errors below and try again.")
    else:
        form = Reservationpageform()
    return render(request, "book.html", {"form": form})
