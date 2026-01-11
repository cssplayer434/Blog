from blog.models import Post, Category

def navbar_content(request):
    posts = Post.objects.filter(status=Post.ACTIVE).order_by('-created_at')
    popular_posts = Post.objects.filter(status=Post.ACTIVE).order_by('-views')[:5]
    trending_posts = Post.objects.filter(status=Post.ACTIVE).order_by('-views')[:3]
    categories = Category.objects.all()
    return {
        'navbar_recent_posts': posts[:4],
        'navbar_featured_posts': posts[:2],
        'navbar_categories': categories[:10],
        'popular_posts': popular_posts,
        'trending_posts': trending_posts,
        'recent_posts_sidebar': posts[:5]
    }
