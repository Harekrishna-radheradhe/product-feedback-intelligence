# Contributing

Contributions are welcome. This is an educational, local NLP prototype; contributions should maintain honesty about its capabilities and keep demonstration data fictional.

## First contribution

1. Fork the repository on GitHub.
2. Clone your fork or download it as a ZIP.
3. Create a branch, for example `git switch -c feature/improve-negation`.
4. Make and test your changes: `python -m unittest -v test_model` and `python model.py`.
5. Run `python app.py` and manually check the sample, a new upload, validation, and CSV export.
6. Commit and push your branch, then open a pull request against the original repository.

Describe the problem, your approach, before/after results, tests, and remaining limitations. Add or update tests when behavior changes. If you change training or validation examples, document why and avoid training on the test set. Do not present synthetic test performance as real-world accuracy.

## Suggested improvements

- Negation and mixed-review handling.
- Multi-topic aspect classification.
- Larger, diverse, responsibly licensed datasets.
- Precision, recall, F1, confusion matrices, and class-wise evaluation.
- Accessibility, responsive charts, and improved filtering.
- More robust CSV parsing and review quality flags.
- Optional pretrained NLP models with documented dependencies and offline fallback.
- Docker deployment and automated test workflows.

No private customer records, confidential files, secrets, keys, or personal details should be committed. New dependencies should be justified and documented.
