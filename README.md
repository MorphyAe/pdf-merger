# pdf-merger

A simple command-line tool to merge multiple PDF files into one.

## Installation

Requires Python 3.8+.

```bash
git clone https://github.com/MorphyAe/pdf-merger.git
cd pdf-merger
pip install -r requirements.txt
```

## Usage

```bash
python merge_pdfs.py file1.pdf file2.pdf file3.pdf -o combined.pdf
```

Files are merged in the order you list them. If you leave out `-o`, the result is saved as `merged.pdf`.

### Options

| Option | Description |
| --- | --- |
| `inputs` | One or more PDF files to merge |
| `-o`, `--output` | Output file name (default: `merged.pdf`) |

## Contributing

Issues and pull requests are welcome. Ideas for improvements:

- Merge only selected page ranges
- Merge every PDF in a folder
- Add bookmarks for each source file

## License

Released under the [MIT License](LICENSE).
