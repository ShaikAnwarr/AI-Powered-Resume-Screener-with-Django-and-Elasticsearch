from django.core.management.base import BaseCommand
import spacy
import sys


class Command(BaseCommand):
    help = 'Download spaCy model for NLP processing'

    def handle(self, *args, **options):
        try:
            self.stdout.write("Checking spaCy model...")
            nlp = spacy.load("en_core_web_sm")
            self.stdout.write(
                self.style.SUCCESS("✓ spaCy model 'en_core_web_sm' is already installed")
            )
        except OSError:
            self.stdout.write("Downloading spaCy model...")
            from spacy.cli import download
            download("en_core_web_sm")
            self.stdout.write(
                self.style.SUCCESS("✓ spaCy model 'en_core_web_sm' downloaded successfully")
            )
