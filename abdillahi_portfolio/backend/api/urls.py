from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AboutViewSet, SkillViewSet, ProjectViewSet, MessageViewSet,QualificationViewSet

router = DefaultRouter()
router.register('about', AboutViewSet)
router.register('skills', SkillViewSet)
router.register('qualifications', QualificationViewSet)
router.register('projects', ProjectViewSet)
router.register('messages', MessageViewSet)

urlpatterns = [
    path('', include(router.urls)),
]