from typing import Sequence
from django.db import transaction
from django.core.management import BaseCommand
from faker import Faker

from blogapp.models import Article, Author, Category, Tag

NUM_AUTHORS = 20
NUM_TAGS = 20
NUM_ARTICLES = 40

fake = Faker('ru_RU')


class Command(BaseCommand):
    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write("Deleting old data...")
        models = [Article, Category, Tag, Author]
        for table in models:
            table.objects.all().delete()

        self.stdout.write("Create authors")
        authors = [Author(name=fake.name(), bio=fake.sentence()) for _ in range(NUM_AUTHORS)]
        Author.objects.bulk_create(authors)
        self.stdout.write(self.style.SUCCESS("Authors successfully created."))

        self.stdout.write("Create categories")
        categories_lst = [
            'Личный',
            'Тематический',
            'Бизнес',
            'Общественный',
            'Корпоративный',
            'Научный',
            'Экспертный',
            'Религиозный',
            'Музыкальный',
            'Видеоблог',
        ]
        categories = [Category(name=cat) for cat in categories_lst]
        Category.objects.bulk_create(categories)
        self.stdout.write(self.style.SUCCESS("Categories successfully created."))

        self.stdout.write("Create tags")
        tag_words = fake.words(nb=NUM_TAGS, unique=True)
        tags = [Tag(name=tag) for tag in tag_words]
        Tag.objects.bulk_create(tags)
        self.stdout.write(self.style.SUCCESS("Tags successfully created."))

        self.stdout.write("Create articles")
        authors_db: Sequence[Author] = Author.objects.only("id").all()
        print("Authors:", authors_db)
        categories_db: Sequence[Category] = Category.objects.only("id").all()
        print("Categories:", categories_db)
        tags_db: Sequence[Tag] = Tag.objects.values_list("id", flat=True)
        print("Tags", tags_db)
        articles = [
            Article(
                title=fake.word().capitalize(),
                content=fake.text(),
                pub_date=fake.date_time_between_dates(datetime_start='-1y', datetime_end='now'),
                author=fake.random_element(elements=authors_db),
                category=fake.random_element(elements=categories_db)
            )
            for _ in range(NUM_ARTICLES)
        ]
        Article.objects.bulk_create(articles)

        articles_db = Article.objects.all()
        for article in articles_db:
            article.tags.set(fake.random_choices(elements=tags_db, length=(fake.random_int(1, 5))))
            article.save()

        self.stdout.write(self.style.SUCCESS("Articles successfully created."))
