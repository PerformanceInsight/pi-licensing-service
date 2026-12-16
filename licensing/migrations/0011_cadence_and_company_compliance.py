from django.db import migrations

NEW_PRODUCTS = ["pi-cadence", "pi-company-compliance"]


def load_products(apps, schema_editor):
    """Cadence Insight and Company Compliance Insight: two modules of one app, each its own licence (catalogue.py)."""
    from licensing import catalogue

    catalogue.load(apps.get_model("licensing", "Product"), apps.get_model("licensing", "Tier"), all_fields=True,
                   only=NEW_PRODUCTS)


class Migration(migrations.Migration):
    dependencies = [("licensing", "0010_tiers_free_starter_professional_enterprise")]
    operations = [migrations.RunPython(load_products, migrations.RunPython.noop)]
