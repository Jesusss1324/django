from django.contrib import admin
# from .models import Gasto
from .models import  ExpenseLine, ExpenseCategory

# Register your models here.
# @admin.register(Gasto)
# class GastoAdmin(admin.ModelAdmin):
list_display = ('descripcion', 'monto', 'fecha')





# admin.site.register(Expense)
admin.site.register(ExpenseLine)
admin.site.register(ExpenseCategory)
