from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction
from shop.models import Product

class Command(BaseCommand):
    help = "Load the existing demo catalog only into an empty database."

    @transaction.atomic
    def handle(self, *args, **options):
        if Product.objects.exists():
            self.stdout.write("Catalog already populated; skipping.")
            return
        call_command("loaddata", "catalog")
