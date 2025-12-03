from django.shortcuts import render, redirect, get_object_or_404
from django.forms import inlineformset_factory
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import ExpenseCategory, PersonalExpense, ExpenseLine
from .forms import ExpenseCategoryForm, PersonalExpenseForm, ExpenseLineForm

@login_required
def category_list(request):
    categories = ExpenseCategory.objects.all()
    return render(request, "categories/category_list.html", {
        "categories": categories
    })

@login_required
def category_create(request):
    if request.method == "POST":
        form = ExpenseCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría creada correctamente.")
            return redirect("categories:list")
    else:
        form = ExpenseCategoryForm()

    return render(request, "categories/category_form.html", {
        "category_form": form
    })

@login_required
def category_edit(request, pk):
    category = get_object_or_404(ExpenseCategory, pk=pk)

    if request.method == "POST":
        form = ExpenseCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría actualizada.")
            return redirect("categories:list")
    else:
        form = ExpenseCategoryForm(instance=category)

    return render(request, "categories/category_form.html", {
        "category_form": form
    })

@login_required
def category_delete(request, pk):
    category = get_object_or_404(ExpenseCategory, pk=pk)
    category.delete()
    messages.success(request, "Categoría eliminada.")
    return redirect("categories:list")



   


def lista_gastos(request):
    gastos = Expense.objects.all()
    return render(request, "lista_gastos.html", {"gastos": gastos})



# def Inicio(request):
#     # return HttpResponse("Creamos nuestra primera vista!")
#     modeloProductos = productos.objects.all().values()
#     template = loader.get_template('productos.html')
#     context = {
#         'modeloProductos': modeloProductos, 
#     }
#     return HttpResponse(template.render(context, request))