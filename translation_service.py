from abc import ABC, abstractmethod
from google.cloud import translate_v2 as translate
import os

class BaseTranslator(ABC):
    """Abstract base class for translation services."""
    @abstractmethod
    def translate_text(self, text: str, target_language: str) -> str:
        """
        Translates a given text to the target language.
        :param text: The text to translate.
        :param target_language: The language code to translate to (e.g., 'te' for Telugu).
        :return: The translated text.
        """
        pass

class GoogleCloudTranslator(BaseTranslator):
    """Translator implementation using Google Cloud Translation API."""
    def __init__(self, project_id: str = None):
        # If project_id is not provided, it will try to infer from environment
        self.client = translate.Client(project=project_id)

    def translate_text(self, text: str, target_language: str) -> str:
        """
        Translates a given text using Google Cloud Translation API.
        :param text: The text to translate.
        :param target_language: The language code to translate to (e.g., 'te' for Telugu).
        :return: The translated text.
        """
        if not text:
            return ""
        
        # Google Cloud Translation API can handle HTML, but for plain text,
        # we don't need to specify format_text='html'
        result = self.client.translate(text, target_language=target_language)
        return result['translatedText']