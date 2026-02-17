from django.shortcuts import render
from django.db.models import Sum
from dashboard.models import SalesData
from django.db.models.functions import TruncMonth
import json


# def analytics_dashboard(request):

#     qs = SalesData.objects.all()

#     total_orders = qs.count()

#     total_sales = qs.aggregate(total=Sum('sales'))['total'] or 0

#     late_orders = qs.filter(late_delivery_risk=1).count()

#     if total_orders > 0:
#         late_percentage = round((late_orders / total_orders) * 100, 2)
#     else:
#         late_percentage = 0

#     category_rows = (
#         qs.values('category_name')
#           .annotate(total_sales=Sum('sales'))
#           .order_by('-total_sales')[:5]
#     )

#     monthly_sales = (
#         qs.annotate(month=TruncMonth('order_date'))
#           .values('month')
#           .annotate(total_sales=Sum('sales'))
#           .order_by('month')
#     )

#     months = []
#     sales_values = []

#     for entry in monthly_sales:
#         if entry['month']:
#             months.append(entry['month'].strftime('%b %Y'))
#             sales_values.append(float(entry['total_sales']))

#     context = {
#         "total_sales": total_sales,
#         "total_orders": total_orders,
#         "months": json.dumps(months),
#         "sales_values": json.dumps(sales_values),
#         "category_rows": category_rows,
#         "late_percentage": late_percentage,
#     }

#     return render(request, 'analytics_dashboard.html', context)
def analytics_dashboard(request):

    qs = SalesData.objects.all()

    total_orders = qs.count()

    total_sales = qs.aggregate(total=Sum('sales'))['total'] or 0

    late_orders = qs.filter(late_delivery_risk=1).count()

    if total_orders > 0:
        late_percentage = round((late_orders / total_orders) * 100, 2)
    else:
        late_percentage = 0

    category_rows = (
        qs.values('category_name')
          .annotate(total_sales=Sum('sales'))
          .order_by('-total_sales')[:5]
    )

    monthly_sales = (
        qs.annotate(month=TruncMonth('order_date'))
          .values('month')
          .annotate(total_sales=Sum('sales'))
          .order_by('month')
    )

    months = []
    sales_values = []

    for entry in monthly_sales:
        if entry['month']:
            months.append(entry['month'].strftime('%b %Y'))
            sales_values.append(float(entry['total_sales']))

    context = {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "months": json.dumps(months),
        "sales_values": json.dumps(sales_values),
        "category_rows": category_rows,
        "late_percentage": late_percentage,
    }

    return render(request, 'analytics_dashboard.html', context)