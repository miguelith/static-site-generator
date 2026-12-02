# Static Site Generator

A static site generator that converts Markdown into HTML, built with Python as part of the [Boot.dev](https://www.boot.dev/) curriculum.

## Features

- Markdown to HTML conversion (headings, lists, code blocks, quotes, links, images, and inline formatting)
- HTML templates with title and content substitution
- Recursive page generation for nested content directories
- Static asset copying
- Configurable base path for deployments such as GitHub Pages
- Unit tests for the parser and page generation

## Usage

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/miguelith/static-site-generator.git
cd static-site-generator
./main.sh
```

`main.sh` builds the site from `content/` into `docs/` and serves it at <http://localhost:8888>.

To build with the GitHub Pages base path:

```bash
./build.sh
```

## Running Tests

```bash
./test.sh
```

## Project Structure

| Path | Purpose |
|---|---|
| `content/` | Markdown source pages |
| `static/` | Static assets copied into the build |
| `docs/` | Generated site (GitHub Pages) |
| `src/` | Generator source and tests |
| `template.html` | HTML template for generated pages |

## Built With

- Python

Created as a hands-on learning project through Boot.dev.
