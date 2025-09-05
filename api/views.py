from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Profile, Skill, Project, Work
from .serializers import ProfileSerializer, SkillSerializer, ProjectSerializer, WorkSerializer
from django.shortcuts import render 

BASE_URL = "http://127.0.0.1:8000/api"

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

class WorkViewSet(viewsets.ModelViewSet):
    queryset = Work.objects.all()
    serializer_class = WorkSerializer

@api_view(['GET'])
def health(request):
    return Response({"status": "ok"})

# Homepage (renders index.html)
def home(request):
    return render(request, "index.html")

