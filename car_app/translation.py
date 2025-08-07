from .models import Car, Comment
from modeltranslation.translator import TranslationOptions,register



@register(Car)
class ProductTranslationOptions(TranslationOptions):
    fields = ('description', )



@register(Comment)
class ProductTranslationOptions(TranslationOptions):
    fields = ('text', )