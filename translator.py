from googletrans import Translator
import nltk
import time

def translate_text(text, dest_language='te'):
    """Translates the given text to the specified destination language by chunking."""
    try:
        # Download necessary NLTK data if not already present
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            print("Downloading NLTK 'punkt' tokenizer...")
            nltk.download('punkt')

        translator = Translator()
        sentences = nltk.sent_tokenize(text)
        translated_sentences = []

        for i, sentence in enumerate(sentences):
            try:
                translated_chunk = translator.translate(sentence, dest=dest_language)
                translated_sentences.append(translated_chunk.text)
                # Add a small delay to avoid rate limiting
                time.sleep(0.5)
            except Exception as e:
                print(f"Error translating chunk {i+1}: {e}. Skipping this chunk.")
                translated_sentences.append(f"[Translation Error for chunk {i+1}]") # Placeholder for failed chunks

        return " ".join(translated_sentences)
    except Exception as e:
        return f"Error during translation: {e}"

if __name__ == "__main__":
    input_file = "alice_chapter1.txt"
    output_file = "alice_chapter1_telugu.txt"

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            english_text = f.read()
        print(f"Read content from {input_file} (first 200 chars):\n{english_text[:200]}...\n")
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
        exit()

    print("Translating text...")
    telugu_translation = translate_text(english_text)

    if telugu_translation.startswith("Error"):
        print(telugu_translation)
    else:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(telugu_translation)
        print(f"Translated text saved to {output_file}")