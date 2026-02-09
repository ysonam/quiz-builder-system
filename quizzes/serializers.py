from rest_framework import serializers
from .models import Quiz, Question, AnswerOption

class AnswerOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnswerOption
        fields = ("id", "text", "is_correct")


class QuestionSerializer(serializers.ModelSerializer):
    options = AnswerOptionSerializer(many=True)

    class Meta:
        model = Question
        fields = ("id", "text", "type", "order", "options")
        read_only_fields = ("order",)


    def validate_options(self, options):
        if not (1 <= len(options) <= 5):
            raise serializers.ValidationError(
                "Each question must have between 1 and 5 answer options."
            )
        return options

    def validate(self, data):
        options = data.get("options", [])
        correct_count = sum(1 for o in options if o.get("is_correct"))

        question_type = data.get("type")

        if question_type == Question.SINGLE and correct_count != 1:
            raise serializers.ValidationError(
                "Single-answer questions must have exactly one correct option."
            )

        if question_type == Question.MULTIPLE and correct_count < 1:
            raise serializers.ValidationError(
                "Multiple-answer questions must have at least one correct option."
            )

        return data


class QuizSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True)

    class Meta:
        model = Quiz
        fields = ("id", "title", "is_published", "questions")
        read_only_fields = ("is_published",)

    def validate_questions(self, questions):
        if not (1 <= len(questions) <= 10):
            raise serializers.ValidationError(
                "A quiz must have between 1 and 10 questions."
            )
        return questions

    def create(self, validated_data):
        questions_data = validated_data.pop("questions")
        user = self.context["request"].user

        quiz = Quiz.objects.create(author=user, **validated_data)

        for idx, question_data in enumerate(questions_data, start=1):
            options_data = question_data.pop("options")

            question = Question.objects.create(
                quiz=quiz,
                order=idx,
                **question_data,
            )

            for option_data in options_data:
                AnswerOption.objects.create(
                    question=question,
                    **option_data,
                )

        return quiz


    def update(self, instance, validated_data):


        questions_data = validated_data.pop("questions", [])

        instance.title = validated_data.get("title", instance.title)
        instance.save()

        instance.questions.all().delete()

        for idx, question_data in enumerate(questions_data, start=1):
            options_data = question_data.pop("options")

            question = Question.objects.create(
                quiz=instance,
                order=idx,
                **question_data,
            )

            for option_data in options_data:
                AnswerOption.objects.create(
                    question=question,
                    **option_data,
                )

        return instance