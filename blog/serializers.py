from rest_framework import serializers
from .models import Article, Kategoriya


class KategoriyaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategoriya
        fields = ['id', 'nomi']


class ArticleSerializer(serializers.ModelSerializer):
    kategoriya_nomi = serializers.CharField(source='kategoriya.nomi', read_only=True)
    muallif_ismi = serializers.CharField(source='muallif.username', read_only=True)

    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'kategoriya', 'kategoriya_nomi', 'muallif_ismi']


    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("Title juda qisqa")
        return value

    # OBJECT LEVEL
    def validate(self, attrs):
        content = attrs.get('content', '')
        if "spam" in content.lower():
            raise serializers.ValidationError("Spam yozma")
        return attrs

    # CREATE
    def create(self, validated_data):
        validated_data['muallif'] = self.context['request'].user
        return super().create(validated_data)