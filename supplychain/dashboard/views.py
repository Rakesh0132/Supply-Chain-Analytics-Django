
from django.shortcuts import render
from django.db.models import Sum
from dashboard.models import SalesData
from django.db.models import Count
from django.db.models import Avg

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
    delayed_category = (
    SalesData.objects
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