# Project Journal: Telugu Book Translator

## Day 1: Friday, August 15, 2025

### Project Inception and Setup

*   **Goal:** Started a new project to translate non-copyrighted books into Telugu.
*   **Initial Approach:** Agreed to start with hardcoded text for initial testing, then move to file I/O.
*   **Project Scaffolding:**
    *   Created `telugu-book-translator` directory.
    *   Set up a Python virtual environment.
    *   Created `requirements.txt` with `googletrans==4.0.0-rc1` and `python-dotenv`.
    *   Installed dependencies.
*   **Core Translation (Hardcoded Text):**
    *   Created `translator.py` with a `translate_text` function.
    *   Hardcoded a small English text snippet.
    *   Successfully translated and printed the hardcoded text.

### File I/O and Debugging

*   **Source Book:** Fetched the first chapter of "Alice's Adventures in Wonderland" from Project Gutenberg and saved it as `alice_chapter1.txt`.
*   **File I/O Implementation:** Modified `translator.py` to read from `alice_chapter1.txt` and write to `alice_chapter1_telugu.txt`.
*   **Debugging `SyntaxError`:** Encountered and resolved a `SyntaxError` due to incorrect multi-line string formatting in `replace` tool usage. Fixed by overwriting the entire file with correctly formatted content.
*   **Debugging `FileNotFoundError`:** Resolved `FileNotFoundError` by ensuring the script was executed from its correct directory using the `directory` argument in `run_shell_command`.
*   **Debugging Translation Error (NoneType):** Encountered `NoneType` error from `googletrans`, indicating issues with large text or rate limiting.
    *   **Solution:** Implemented text chunking (by sentence) using `nltk` and added `time.sleep(0.5)` delays between translation requests.
    *   Added `nltk` to `requirements.txt` and installed it.
    *   **Debugging NLTK `punkt_tab`:** Faced persistent `punkt_tab` resource not found errors.
        *   Attempted in-script downloads and manual `nltk.download('punkt')`.
        *   **Final Fix:** Manually downloaded `nltk.download('punkt_tab')` from the command line, which resolved the issue.
*   **Successful Translation:** The script successfully read `alice_chapter1.txt`, translated it chunk by chunk, and saved the full Telugu translation to `alice_chapter1_telugu.txt`.
