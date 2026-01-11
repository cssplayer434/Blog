from django.core.management.base import BaseCommand
from blog.models import Category, Post

class Command(BaseCommand):
    help = 'Populate database with dummy SEO posts'

    def handle(self, *args, **kwargs):
        seo_cat, _ = Category.objects.get_or_create(title='SEO', slug='seo')
        
        posts = [
            {
                'title': 'The Ultimate Guide to SEO in 2025',
                'slug': 'ultimate-guide-seo-2025',
                'intro': 'Learn the latest strategies to rank higher on Google.',
                'body': 'SEO is constantly evolving. In this guide, we cover...',
                'status': Post.ACTIVE
            },
            {
                'title': 'On-Page SEO Checklist',
                'slug': 'on-page-seo-checklist',
                'intro': 'Ensure your pages are perfectly optimized with this checklist.',
                'body': 'From title tags to meta descriptions, here is what you need...',
                'status': Post.ACTIVE
            },
            {
                'title': 'Keyword Research Mastery',
                'slug': 'keyword-research-mastery',
                'intro': 'Find the hidden gems that your competitors are missing.',
                'body': 'Keywords are the foundation of SEO. Here is how to find them...',
                'status': Post.ACTIVE
            }
        ]

        for p in posts:
            Post.objects.get_or_create(
                category=seo_cat,
                title=p['title'],
                slug=p['slug'],
                defaults={'intro': p['intro'], 'body': p['body'], 'status': p['status']}
            )
            
        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(posts)} posts for SEO category'))
