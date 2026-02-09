from rest_framework import generics
from .models import Quiz
from .serializers import QuizSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404

class QuizCreateView(generics.CreateAPIView):
    serializer_class = QuizSerializer


class QuizUpdateView(generics.UpdateAPIView):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer

    def get_object(self):
        quiz = super().get_object()

        if quiz.author != self.request.user:
            raise PermissionDenied("You are not the author of this quiz.")

        if quiz.is_published:
            raise PermissionDenied("Published quizzes cannot be edited.")

        return quiz


class MyQuizListView(generics.ListAPIView):
    serializer_class = QuizSerializer

    def get_queryset(self):
        return Quiz.objects.filter(author=self.request.user)


class QuizPublishView(generics.UpdateAPIView):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer

    def update(self, request, *args, **kwargs):
        quiz = self.get_object()

        if quiz.author != request.user:
            raise PermissionDenied("You are not the author of this quiz.")

        if quiz.is_published:
            return Response(
                {"detail": "Quiz is already published."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        quiz.is_published = True
        quiz.save()

        serializer = self.get_serializer(quiz)
        return Response(serializer.data)


class PublishedQuizListView(generics.ListAPIView):
    serializer_class = QuizSerializer

    def get_queryset(self):
        return Quiz.objects.filter(is_published=True)


class QuizDeleteView(generics.DestroyAPIView):
    queryset = Quiz.objects.all()

    def get_object(self):
        quiz = super().get_object()

        if quiz.author != self.request.user:
            raise PermissionDenied("You are not allowed to delete this quiz.")

        return quiz