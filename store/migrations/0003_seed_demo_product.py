from django.db import migrations


def add_demo_product(apps, schema_editor):
    Product = apps.get_model('store', 'Product')

    Product.objects.get_or_create(
        name='Laptop',
        defaults={
            'description': 'High performance laptop for everyday use.',
            'price': 10000,
            'image': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853',
            'stock': 10,
            'category': 'Electronics',
        }
    )


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0002_product_category'),
    ]

    operations = [
        migrations.RunPython(add_demo_product, migrations.RunPython.noop),
    ]