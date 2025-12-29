from django.shortcuts import render, redirect
from .models import Expense
from .forms import ExpenseForm
from django.db.models import Sum

def index(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ExpenseForm()

    expenses = Expense.objects.all()
    total_amount = expenses.aggregate(Sum("amount")) ["amount__sum"] or 0 
    
    return render(request, 'expenses/index.html',{
        'expenses' : expenses,
        'form' : form,
        'total_amount' : total_amount

    })




