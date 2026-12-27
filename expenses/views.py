from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ExpenseForm
from .models import Expense


def home(request, pk=None):
    """List expenses; add a new one, or edit one when pk is given."""
    expense = get_object_or_404(Expense, pk=pk) if pk else None
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")

    expenses = Expense.objects.all()
    selected = request.GET.get("category", "")
    if selected:
        expenses = expenses.filter(category=selected)

    return render(request, "expenses/home.html", {
        "form": form,
        "editing": expense,
        "expenses": expenses,
        "total": expenses.aggregate(total=Sum("amount"))["total"] or 0,
        "categories": Expense.CATEGORIES,
        "selected": selected,
    })


@require_POST
def delete(request, pk):
    get_object_or_404(Expense, pk=pk).delete()
    return redirect("home")