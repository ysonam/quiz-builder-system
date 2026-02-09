from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied, ValidationError

from quizzes.models import Quiz, Question, AnswerOption
from .models import QuizAttempt, QuestionAttempt
from .serializers import QuizSubmissionSerializer
from .services.scoring import (
    score_single_answer,
    score_multiple_answers,
)
from .serializers import QuizAttemptResultSerializer

class QuizSubmitView(generics.CreateAPIView):
    serializer_class = QuizSubmissionSerializer

    def create(self, request, *args, **kwargs):
        quiz = get_object_or_404(Quiz, id=kwargs["quiz_id"])

        if not quiz.is_published:
            raise PermissionDenied("Quiz is not published.")

        if quiz.author == request.user:
            raise PermissionDenied("You cannot attempt your own quiz.")

        if QuizAttempt.objects.filter(quiz=quiz, user=request.user).exists():
            raise ValidationError("You have already attempted this quiz.")

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        answers_map = {
            str(a["question_id"]): set(map(str, a.get("selected_option_ids", [])))
            for a in serializer.validated_data["answers"]
        }

        total_score = 0.0
        question_scores = []

        questions = quiz.questions.prefetch_related("options")

        with transaction.atomic():
            attempt = QuizAttempt.objects.create(
                quiz=quiz,
                user=request.user,
                score=0.0,
            )

            for question in questions:
                selected_ids = answers_map.get(str(question.id), set())

                all_option_ids = {str(o.id) for o in question.options.all()}
                correct_option_ids = {
                    str(o.id) for o in question.options.all() if o.is_correct
                }

                # Validation
                if not selected_ids.issubset(all_option_ids):
                    raise ValidationError("Invalid option selected.")

                # Scoring
                if question.type == Question.SINGLE:
                    score = score_single_answer(
                        correct_option_id=next(iter(correct_option_ids)),
                        selected_option_ids=selected_ids,
                    )
                else:
                    score = score_multiple_answers(
                        correct_option_ids=correct_option_ids,
                        all_option_ids=all_option_ids,
                        selected_option_ids=selected_ids,
                    )

                QuestionAttempt.objects.create(
                    quiz_attempt=attempt,
                    question=question,
                    score=score,
                )

                question_scores.append(score)
                total_score += score

            # Normalize score to percentage
            final_score = round(
                (total_score / len(questions)) * 100, 2
            )

            attempt.score = final_score
            attempt.save()

        return Response(
            {
                "quiz_id": quiz.id,
                "score_percentage": final_score,
                "questions": [
                    {"question_id": q.id, "score": round(s,2)}
                    for q, s in zip(questions, question_scores)
                ],
            },
            status=status.HTTP_201_CREATED,
        )

class MyAttemptsListView(generics.ListAPIView):
    serializer_class = QuizAttemptResultSerializer

    def get_queryset(self):
        return (
            QuizAttempt.objects
            .filter(user=self.request.user)
            .select_related("quiz")
            .prefetch_related("question_attempts__question")
            .order_by("-created_at")
        )

class QuizAttemptsForAuthorView(generics.ListAPIView):
    serializer_class = QuizAttemptResultSerializer

    def get_queryset(self):
        quiz = get_object_or_404(
            Quiz,
            id=self.kwargs["quiz_id"],
            author=self.request.user,
        )

        return (
            QuizAttempt.objects
            .filter(quiz=quiz)
            .select_related("user", "quiz")
            .prefetch_related("question_attempts__question")
            .order_by("-created_at")
        )

