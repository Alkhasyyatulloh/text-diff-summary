# text-diff-summary

Summarize the difference between two text files: added/removed lines and similarity.

## Features
- Unified diff output on request
- Similarity percentage
- Line counts for both files
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 text_diff_summary.py old.txt new.txt --diff
python3 text_diff_summary.py --help
```

## Tests

```bash
python3 -m unittest test_text_diff_summary -v
```

## License

MIT
