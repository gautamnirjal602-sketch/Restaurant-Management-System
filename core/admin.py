
from django.contrib import admin
from .models import MenuItem, DiningTable, Reservation, Order, Inventory

admin.site.register(MenuItem)
admin.site.register(DiningTable)
admin.site.register(Reservation)
admin.site.register(Order)
admin.site.register(Inventory)
