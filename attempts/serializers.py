from rest_framework import serializers
from .models import QuestionAttempt,QuizAttempt

class QuestionAnswerSerializer(serializers.Serializer):
    question_id = serializers.UUIDField()
    selected_option_ids = serializers.ListField(
        child=serializers.UUIDField(),
        required=False,
    )


class QuizSubmissionSerializer(serializers.Serializer):
    answers = QuestionAnswerSerializer(many=True)


class QuestionAttemptResultSerializer(serializers.ModelSerializer):
    question_id = serializers.UUIDField(source="question.id")

    class Meta:
        model = QuestionAttempt
        fields = ("question_id", "score")

class QuizAttemptResultSerializer(serializers.ModelSerializer):
    quiz_id = serializers.UUIDField(source="quiz.id")
    quiz_title = serializers.CharField(source="quiz.title")
    questions = QuestionAttemptResultSerializer(
        source="question_attempts", many=True
    )

    class Meta:
        model = QuizAttempt
        fields = (
            "quiz_id",
            "quiz_title",
            "score",
            "created_at",
            "questions",
        )
