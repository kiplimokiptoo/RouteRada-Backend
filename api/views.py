from rest_framework import permissions, viewsets

from .models import Comment, CrowdReport, FavoriteRoute, Route, Stop
from .serializers import (
    CommentSerializer,
    CrowdReportSerializer,
    FavoriteRouteSerializer,
    RouteSerializer,
    StopSerializer,
)


class RouteViewSet(viewsets.ModelViewSet):
    queryset = Route.objects.all()
    serializer_class = RouteSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        location = self.request.query_params.get('location')
        if location:
            queryset = queryset.filter(location__icontains=location)
        return queryset


class StopViewSet(viewsets.ModelViewSet):
    queryset = Stop.objects.all()
    serializer_class = StopSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class CrowdReportViewSet(viewsets.ModelViewSet):
    queryset = CrowdReport.objects.all().order_by('-created_at')
    serializer_class = CrowdReportSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        route_id = self.request.query_params.get('route')
        location = self.request.query_params.get('location')
        if route_id:
            queryset = queryset.filter(route_id=route_id)
        if location:
            queryset = queryset.filter(route__location__icontains=location)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FavoriteRouteViewSet(viewsets.ModelViewSet):
    queryset = FavoriteRoute.objects.all()
    serializer_class = FavoriteRouteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
