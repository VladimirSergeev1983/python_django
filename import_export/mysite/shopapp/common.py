from csv import DictReader
from io import TextIOWrapper
from typing import Sequence

from django.contrib.auth.models import User
from shopapp.models import Product, Order


def save_csv_products(file, encoding):
    csv_file = TextIOWrapper(
        file,
        encoding=encoding,
    )
    reader = DictReader(csv_file)

    products = [
        Product(**row)
        for row in reader
    ]
    Product.objects.bulk_create(products)
    return products


def save_csv_orders(file, encoding):
    csv_file = TextIOWrapper(
        file,
        encoding=encoding,
    )
    reader = DictReader(csv_file)

    orders = []

    for row in reader:
        user_obj = User.objects.get(username=row["user"])
        products_obj = []
        for item in row["products"].split(','):
            product_obj, _ = Product.objects.get_or_create(name=item.strip())
            products_obj.append(product_obj)

        order, _ = Order.objects.get_or_create(
            delivery_address=row["delivery_address"],
            promocode=row["promocode"],
            user=user_obj,
        )
        order.products.add(*products_obj)
        orders.append(order)

    return orders
