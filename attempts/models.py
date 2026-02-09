import uuid
from django.db import models
from django.conf import settings
from quizzes.models import Quiz, Question


class QuizAttempt(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="attempts",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quiz_attempts",
    )

    score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("quiz", "user")

    def __str__(self):
        return f"{self.user} - {self.quiz}"


class QuestionAttempt(models.Model):
    quiz_attempt = models.ForeignKey(
        QuizAttempt,
        on_delete=models.CASCADE,
        related_name="question_attempts",
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
    )
    score = models.FloatField()

    def __str__(self):
        return f"{self.quiz_attempt} - {self.question}"
