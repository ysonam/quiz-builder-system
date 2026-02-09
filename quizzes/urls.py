from django.urls import path
from .views import QuizCreateView, MyQuizListView,PublishedQuizListView,QuizUpdateView,QuizPublishView,QuizDeleteView

urlpatterns = [
    path("quiz_create/", QuizCreateView.as_view(), name="quiz_create"),
    path("myquiz/", MyQuizListView.as_view(), name="myquiz"),
    path("published/", PublishedQuizListView.as_view(), name="published-quizzes"),
    path("update/<uuid:pk>/", QuizUpdateView.as_view(), name="quiz-update"),
    path("publish/<uuid:pk>/", QuizPublishView.as_view(), name="quiz-publish"),

    path("delete/<uuid:pk>/", QuizDeleteView.as_view(), name="quiz-delete"),

]
