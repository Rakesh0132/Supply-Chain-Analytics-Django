import csv
from dashboard.models import SalesData

def run():
    objects = []

    with open('supply_chain.csv', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            objects.append(
                SalesData(
                    order_id=int(row.get('Order Id', 0)),
                    product_name=row.get('Product Name', ''),
                    category_name=row.get('Category Name', ''),
                    quantity=int(row.get('Order Item Quantity', 0)),
                    sales=float(row.get('Sales per customer', 0)),
                    delivery_status=row.get('Delivery Status', ''),
                    late_delivery_risk=int(row.get('Late_delivery_risk', 0)),
                    shipping_real_days=int(row.get('Days for shipping (real)', 0)),
                    shipping_scheduled_days=int(row.get('Days for shipment (scheduled)', 0)),
                )
            )

    SalesData.objects.bulk_create(objects, batch_size=1000)

    print("Structured data imported successfully!")
