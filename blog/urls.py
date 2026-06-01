from django.urls import path
from .views import *

urlpatterns = [

    path(
        'categories/',
        CategoryListCreateView.as_view()
    ),

    path(
        'categories/<int:pk>/',
        CategoryDetailView.as_view()
    ),

    path(
        'posts/',
        PostListCreateView.as_view()
    ),

    path(
        'posts/<int:pk>/',
        PostDetailView.as_view()
    ),

    path(
        'comments/',
        CommentListCreateView.as_view()
    ),

    path(
        'comments/<int:pk>/',
        CommentDetailView.as_view()
    ),

    path(
        'posts/<int:pk>/like/',
        LikeView.as_view()
    ),
]