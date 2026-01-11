from django.core.management.base import BaseCommand
from blog.models import Category, Post

class Command(BaseCommand):
    help = 'Populate database with targeted SEO posts for the mega menu'

    def handle(self, *args, **kwargs):
        seo_cat, _ = Category.objects.get_or_create(title='SEO', slug='seo')
        
        # Define the specific posts we want to link to from the menu
        target_posts = [
            # SEO Basics
            {
                'title': 'What is SEO? A Comprehensive Introduction',
                'slug': 'what-is-seo', 
                'intro': 'Search Engine Optimization (SEO) is the practice of orienting your website to rank higher on a search engine results page (SERP) so that you receive more traffic.',
                'body': '<p>SEO stands for Search Engine Optimization...</p>'
            },
            {
                'title': 'The Ultimate Guide to SEO in 2025',
                'slug': 'ultimate-guide-seo-2025', # Maps to "SEO Guide"
                'intro': 'Everything you need to know about SEO in 2025.',
                'body': '<p>This is the ultimate guide...</p>'
            },
            {
                'title': 'Keyword Research Mastery',
                'slug': 'keyword-research-mastery', # Maps to "Keyword Research"
                'intro': 'How to find the right keywords for your business.',
                'body': '<p>Keywords are critical...</p>'
            },
            {
                'title': 'On-Page SEO Checklist',
                'slug': 'on-page-seo-checklist', # Maps to "On-Page SEO"
                'intro': 'Optimize your individual pages to rank higher.',
                'body': '<p>Follow this checklist...</p>'
            },
            # Advanced SEO
            {
                'title': 'Technical SEO: The Complete Guide',
                'slug': 'technical-seo',
                'intro': 'Ensure your site is crawlable and indexable.',
                'body': '<p>Technical SEO involves...</p>'
            },
            {
                'title': 'Link Building Strategies that Work',
                'slug': 'link-building',
                'intro': 'How to acquire high-quality backlinks.',
                'body': '<p>Links are a major ranking factor...</p>'
            },
            {
                'title': 'Local SEO: Ranking Your Business Locally',
                'slug': 'local-seo',
                'intro': 'Capture local search traffic effectively.',
                'body': '<p>Local SEO is vital for physical businesses...</p>'
            },
            {
                'title': 'Google Algorithm Updates History',
                'slug': 'algorithm-updates',
                'intro': 'A timeline of major Google search updates.',
                'body': '<p>Keeping up with algorithms...</p>'
            }
        ]

        for p in target_posts:
            post, created = Post.objects.get_or_create(
                slug=p['slug'],
                defaults={
                    'category': seo_cat,
                    'title': p['title'],
                    'intro': p['intro'],
                    'body': p['body'],
                    'status': Post.ACTIVE
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created post: {p['title']}"))
            else:
                self.stdout.write(f"Post already exists: {p['title']}")
                
        self.stdout.write(self.style.SUCCESS(f'Successfully ensured {len(target_posts)} specific posts exist.'))
