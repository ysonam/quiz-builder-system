from django.urls import path
from .views import QuizSubmitView,MyAttemptsListView,QuizAttemptsForAuthorView

urlpatterns = [
    path(
        "submit/<uuid:quiz_id>/",QuizSubmitView.as_view(),name="quiz-submit",
    ),

   path(
        "mine/",
        MyAttemptsListView.as_view(),
        name="my-attempts",
    ),
    path(
        "author_quiz_analytics/<uuid:quiz_id>/",
        QuizAttemptsForAuthorView.as_view(),
        name="quiz-attempts-author",
    ),

]
