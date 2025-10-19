from blog.models import Post

post = Post.objects.get(id=5)

post.tags.add("music","ai")