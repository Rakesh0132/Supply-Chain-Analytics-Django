
from django.shortcuts import render
from django.db.models import Sum
from httpx import request
from dashboard.models import SalesData
from django.db.models import Count
from django.db.models import Avg
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils.dateparse import parse_date
from django.http import HttpResponse
import csv
import json

@login_required
def analytics_dashboard(request):

    # Basic KPIs
    total_orders = SalesData.objects.count()
    total_sales = SalesData.objects.aggregate(total=Sum('sales'))['total'] or 0
    late_orders = SalesData.objects.filter(late_delivery_risk=1).count()
    on_time_orders = total_orders - late_orders
    late_percentage = round((late_orders / total_orders) * 100, 2) if total_orders > 0 else 0

    # Top 5 Categories
    category_sales = (
        SalesData.objects
        .values('category_name')
        .annotate(total_sales=Sum('sales'))
        .order_by('-total_sales')[:5]
    )

    
    
    context = {
        'total_orders': total_orders,
        'total_sales': round(total_sales, 2),
        'late_orders': late_orders,
        'on_time_orders': on_time_orders,
        'late_percentage': late_percentage,
        'category_sales': category_sales,
    }

    return render(request, 'analytics_dashboard.html', context)


def insights_page(request):

    total_orders = SalesData.objects.count()
    late_orders = SalesData.objects.filter(late_delivery_risk=1).count()
    ontime_orders = total_orders - late_orders
    late_percentage = round((late_orders / total_orders) * 100, 2) if total_orders > 0 else 0
    ontime_percentage = 100 - late_percentage

    # Average shipping delay
    avg_delay = SalesData.objects.aggregate(
        delay=Sum('shipping_real_days') - Sum('shipping_scheduled_days')
    )

    # Most delayed category
    delayed_category = (SalesData.objects
        .filter(late_delivery_risk=1)
        .values('category_name')
        .annotate(count=Sum('late_delivery_risk'))
        .order_by('-count')
        .first()
)

    most_delayed_category = delayed_category['category_name'] if delayed_category else "N/A"

    avg_shipping_days = SalesData.objects.aggregate(
    Avg('shipping_real_days'))['shipping_real_days__avg'] or 0

    avg_scheduled_days = SalesData.objects.aggregate(
    Avg('shipping_scheduled_days'))['shipping_scheduled_days__avg'] or 0

    avg_delay = round(avg_shipping_days - avg_scheduled_days, 2)
    context = {
        'total_orders': total_orders,
        'late_orders': late_orders,
        'ontime_orders': ontime_orders,
        'late_percentage': late_percentage,
        'ontime_percentage': ontime_percentage,
        'avg_shipping_days': round(avg_shipping_days, 2),
        'avg_scheduled_days': round(avg_scheduled_days, 2),
        'avg_delay': avg_delay,
    }

    return render(request, 'insights.html', context)
@login_required
def orders_page(request):
    
    orders = SalesData.objects.all().order_by('-order_date')

    # Search
    search_query = request.GET.get('search')
    if search_query:
        orders = orders.filter(order_id__icontains=search_query)

    # Status Filter
    status = request.GET.get('status')
    if status == 'late':
        orders = orders.filter(late_delivery_risk=1)
    elif status == 'ontime':
        orders = orders.filter(late_delivery_risk=0)

    # Date Filter
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    if start_date and end_date and start_date != "None" and end_date != "None":
        orders = orders.filter(order_date__range=[start_date, end_date])

    # EXPORT CSV (Must be before pagination)
    if 'export' in request.GET:
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'

        writer = csv.writer(response)
        writer.writerow(['Order ID', 'Order Date', 'Category', 'Sales', 'Status'])

        for order in orders:
            writer.writerow([
                order.order_id,
                order.order_date,
                order.category_name,
                order.sales,
                "Late" if order.late_delivery_risk == 1 else "On Time"
            ])

        return response

    # 📄 Pagination
    paginator = Paginator(orders, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'orders.html', {
        'page_obj': page_obj,
        'search_query': search_query,
        'status': status,
        'start_date': start_date,
        'end_date': end_date,
    })
@login_required
def performance_page(request):

    total_orders = SalesData.objects.count()
    total_sales = SalesData.objects.aggregate(total=Sum('sales'))['total'] or 0

    avg_order_value = round(total_sales / total_orders, 2) if total_orders > 0 else 0

    late_orders = SalesData.objects.filter(late_delivery_risk=1).count()
    late_percentage = round((late_orders / total_orders) * 100, 2) if total_orders > 0 else 0

    # Best Category
    best_category = (
        SalesData.objects
        .values('category_name')
        .annotate(total_sales=Sum('sales'))
        .order_by('-total_sales')
        .first()
    )

    best_category_name = best_category['category_name'] if best_category else "N/A"
    best_category_sales = best_category['total_sales'] if best_category else 0

    # 🔥 Top 5 Categories (for visual progress bars)
    category_data = list(
        SalesData.objects
        .values('category_name')
        .annotate(total_sales=Sum('sales'))
        .order_by('-total_sales')[:5]
    )

    # Find max sales to calculate percentage width
    max_sales = category_data[0]['total_sales'] if category_data else 1

    for item in category_data:
        item['percentage'] = round((item['total_sales'] / max_sales) * 100, 2)

    context = {
        'total_orders': total_orders,
        'total_sales': round(total_sales, 2),
        'avg_order_value': avg_order_value,
        'late_percentage': late_percentage,
        'best_category_name': best_category_name,
        'best_category_sales': round(best_category_sales, 2),
        'category_data': category_data,
    }

    return render(request, 'performance.html', context)