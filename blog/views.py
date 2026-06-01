from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    IsAuthenticated,
    IsAuthenticatedOrReadOnly
)
from django_filters.rest_framework import (
    DjangoFilterBackend
)
from rest_framework.filters import (
    SearchFilter,
    OrderingFilter
)

from .models import (
    Category,
    Post,
    Comment,
    Like
)

from .serializers import (
    CategorySerializer,
    PostSerializer,
    CommentSerializer
)

from .permissions import (
    IsOwnerOrReadOnly
)

class CategoryListCreateView(
    generics.ListCreateAPIView
):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]


class CategoryDetailView(
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]
    
class PostListCreateView(
    generics.ListCreateAPIView
):

    queryset = Post.objects.all()

    serializer_class = PostSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = [
        'category'
    ]

    search_fields = [
        'title'
    ]

    ordering_fields = [
        'created_at'
    ]

    def perform_create(
        self,
        serializer
    ):
        serializer.save(
            author=self.request.user
        )
        
class PostDetailView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Post.objects.all()

    serializer_class = PostSerializer

    permission_classes = [
        IsOwnerOrReadOnly
    ]
class CommentListCreateView(
    generics.ListCreateAPIView
):

    queryset = Comment.objects.all()

    serializer_class = CommentSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

    def perform_create(
        self,
        serializer
    ):
        serializer.save(
            user=self.request.user
        )
        
class CommentDetailView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Comment.objects.all()

    serializer_class = CommentSerializer

    permission_classes = [
        IsOwnerOrReadOnly
    ]
    
class LikeView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request,
        pk
    ):

        post = Post.objects.get(
            pk=pk
        )

        like, created = Like.objects.get_or_create(
            user=request.user,
            post=post
        )

        if not created:
            return Response(
                {
                    "error":
                    "Already liked"
                },
                status=400
            )

        return Response(
            {
                "message":
                "Liked"
            },
            status=201
        )

    def delete(
        self,
        request,
        pk
    ):

        Like.objects.filter(
            user=request.user,
            post_id=pk
        ).delete()

        return Response(
            {
                "message":
                "Like removed"
            }
        )
        
