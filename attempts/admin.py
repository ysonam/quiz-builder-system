from django.contrib import admin
from .models import QuizAttempt, QuestionAttempt

admin.site.register(QuizAttempt)
admin.site.register(QuestionAttempt)
