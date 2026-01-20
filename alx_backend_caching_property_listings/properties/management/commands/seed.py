from django.core.management import BaseCommand
from faker import Faker
from properties.models import Property

class Command(BaseCommand):
    help = "seed the database with listings"

    def handle(self, *args, **kwargs):
        faker = Faker()
        for i in range(100):
            title = faker.name()
            price = faker.random_int(min=100000, max=2000000)
            description = faker.sentence(nb_words=6)
            location = faker.city()

            Property.objects.create(
                title = title,
                price = price,
                description = description,
                location = location        
            )
        self.stdout.write(self.style.SUCCESS('Created 100 sample properties.'))

