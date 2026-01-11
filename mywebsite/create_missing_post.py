from blog.models import Post, Category

def create_missing_post():
    try:
        category = Category.objects.get(slug='seo')
        post, created = Post.objects.get_or_create(
            slug='seo-in-2025',
            defaults={
                'title': 'SEO in 2025: The Future of Search',
                'intro': 'What to expect in the coming year.',
                'body': 'Detailed analysis of upcoming SEO trends...',
                'category': category,
                'status': Post.ACTIVE
            }
        )
        if created:
            print("Successfully created post: 'seo-in-2025'")
        else:
            print("Post 'seo-in-2025' already exists.")
    except Category.DoesNotExist:
        print("Error: Category 'seo' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    create_missing_post()
