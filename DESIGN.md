# Design Document: Telugu Book Translator

## 1. Project Goal

The primary goal of this project is to translate non-copyrighted books from English into Telugu, making classic literature accessible to a wider audience.

## 2. Architecture Overview

The application processes a book by reading its content, breaking it into manageable chunks, translating each chunk, and then reassembling the translated parts into a new output file.

```
+-----------------+      +-------------------+      +--------------------+      +--------------------+
|   Input File    |----->|  Text Chunking    |----->|     Translator     |----->|    Output File     |
|  (e.g., .txt)   |      |  (NLTK, by sentence) |      |   (googletrans)    |      |  (Translated .txt) |
+-----------------+      +-------------------+      +--------------------+      +--------------------+
```

## 3. Components

### 3.1. Input/Output Handler

*   **Purpose:** To read the content of the source book file and write the translated content to a new file.
*   **Input:** File path to the English book (e.g., `alice_chapter1.txt`).
*   **Output:** File path for the translated Telugu book (e.g., `alice_chapter1_telugu.txt`).
*   **Implementation:** Standard Python file I/O operations (`open()`, `read()`, `write()`).

### 3.2. Text Chunking

*   **Purpose:** To break down large texts into smaller, manageable segments suitable for translation APIs, which often have character limits per request.
*   **Library:** `nltk` (Natural Language Toolkit).
*   **Method:** Primarily uses `nltk.sent_tokenize` to split the text into individual sentences.
*   **Considerations:** For very large books, paragraph-level chunking or more advanced strategies might be needed to maintain context.

### 3.3. Translator Core (`translate_text`)

*   **Purpose:** To perform the actual translation of text chunks from English to Telugu.
*   **Library:** `googletrans` (a third-party library that interfaces with Google Translate).
*   **Input:** A string representing a text chunk.
*   **Output:** A string containing the translated text chunk.
*   **Error Handling:** Includes basic `try-except` blocks to catch translation errors for individual chunks and provides a placeholder message.
*   **Rate Limiting:** Incorporates `time.sleep()` delays between translation requests to avoid hitting API rate limits.

## 4. Data Flow

1.  The script reads the entire content of the specified input file.
2.  The content is passed to the `translate_text` function.
3.  Inside `translate_text`, the text is tokenized into sentences.
4.  Each sentence is sent to the `googletrans` library for translation.
5.  Translated sentences are collected, with small delays between requests.
6.  The collected translated sentences are joined back into a single string.
7.  The final translated string is written to the specified output file.

## 5. Dependencies

The project relies on the following external Python libraries, as listed in `requirements.txt`:

*   `googletrans==4.0.0-rc1`
*   `python-dotenv`
*   `nltk`
