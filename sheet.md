> built 2026-12-23 21:51 UTC from edc3b77 (master) · sheet 0.0.5. Details: build_info.json

# index.html.md

# sheet

Tools to extract content from ipython (jupyter) notebooks

To install:	`pip install sheet`

# Examples

## Getting the filepath of the current notebook

```python
filepath = get_path_of_current_notebook()
# Example: '~/my_notebook_folder/some_notebook.ipynb'
```

## Access to cells of a notebook given its filepath

```python

from sheet.contents import get_ipynb_cells, get_ipynb_cells_source
filepath = '~/my_notebook_folder/some_notebook.ipynb'

cells = get_ipynb_cells(filepath)
assert type(cells), type(cells[0]) == (list, dict)

cells = get_ipynb_cells_source(filepath)
assert type(cells), type(cells[0]) == (list, str)
```

```python

from sheet.contents import get_ipynb_cells_full_text
notebook_text = get_ipynb_cells_full_text(filepath)
print(notebook_text)
```

## Search the cells of a single notebook

Index and search the cells of a notebook

```python
from sheet import SingleNotebookSearch

search = SingleNotebookSearch(src=None)  # if no filepath (src) to a notebook is given, will use the "current notebook"

result_indices = search('lines iterize')
print(result_indices)
print("\n---- Contents of first hit ----")
print(search[result_indices[0]])  # print the contents of the first result
```

```none
[70 225 226 198 199 196 200 201 193 197]

---- Contents of first hit ----
process_wf = Line(
    partial(fixed_step_chunker, chk_size=DFLT_CHK_SIZE),
    iterize(process_chk)
)
```

## Search the contents of the notebooks under a directory

```python

from sheet.contents import SearchNotebooks

search = SearchNotebooks('~/my_notebooks_folder', max_levels=0)  # enter max_levels=None for full recursive
search('bayesian')
```

```none
array(['Spyn 01 - Potentials.ipynb',
       'Bayes 01 - Potentials-Only explanation.ipynb', 'taped.ipynb',
       'separation of concerns - how py2store does it.ipynb',
       'equate.ipynb', 'peruse.ipynb',
       'hum, taped, lined -- feeding audio to a pipeline.ipynb',
       'owner.ipynb', 'best of 2020.ipynb',
       'Bayes 02 - Potentials - And drug data example.ipynb'],
      dtype=object)
```

Okay, we have a list of notebooks that match our query
(i.e. the highest average alignment to our query – not just keyword matching!),
but what cells in particular have the highest relevance?

Well, we can now peruse our notebook at that level, with a notebook cells searcher.
(Note: You can combine both to make a cell-level searcher from the folder level.)

```python
ss = search.search_notebook('Spyn 01 - Potentials.ipynb')
ss('bayesian')
```

```none
array([['Spyn 01 - Potentials.ipynb', 6],
       ['Spyn 01 - Potentials.ipynb', 2],
       ['Spyn 01 - Potentials.ipynb', 71],
       ['Spyn 01 - Potentials.ipynb', 88],
       ['Spyn 01 - Potentials.ipynb', 91],
       ['Spyn 01 - Potentials.ipynb', 84],
       ['Spyn 01 - Potentials.ipynb', 85],
       ['Spyn 01 - Potentials.ipynb', 86],
       ['Spyn 01 - Potentials.ipynb', 87],
       ['Spyn 01 - Potentials.ipynb', 82]], dtype=object)
```

```python
ss['Spyn 01 - Potentials.ipynb', 6]
```

```none
'# Potentials - A key data structure to Discrete Bayesian Inference'
```

```python
ss['Spyn 01 - Potentials.ipynb', 87]
```

```none
'### Making a few potentials from pts data'
```


# api.html.md

# API reference

| [`sheet`](_autosummary/sheet.html.md#module-sheet)   | Grab stuff from an ipython/jupyter notebook.   |
|-----------------------------------------------------------------------|------------------------------------------------|


# _autosummary/sheet.html.md

# sheet

Grab stuff from an ipython/jupyter notebook.

### Modules

| [`ast_code_parsing`](_autosummary/sheet.ast_code_parsing.html.md#module-sheet.ast_code_parsing)   | Tools to parse code                                                                           |
|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| [`contents`](_autosummary/sheet.contents.html.md#module-sheet.contents)                   | Read the cells of ipynb notebooks and search them (one notebook, or a directory of them).     |
| [`current_notebook`](_autosummary/sheet.current_notebook.html.md#module-sheet.current_notebook)   | Old code that was used to do things like get notebook lists, urls/rootdir thereof, kernel ids |
| [`util`](_autosummary/sheet.util.html.md#module-sheet.util)                           | General utils                                                                                 |


# _autosummary/sheet.ast_code_parsing.html.md

# sheet.ast_code_parsing

Tools to parse code

### Functions

| [`annotate_lines`](_autosummary/sheet.ast_code_parsing.html.md#sheet.ast_code_parsing.annotate_lines)(code_str)                      | Generate (annotation, line) pairs where annotation indicates if the line is a (Annot).CODE, .COMMENT or .SPACE   |
|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| [`code_blocks`](_autosummary/sheet.ast_code_parsing.html.md#sheet.ast_code_parsing.code_blocks)(code_str[, include_line_numbers]) | Extract code blocks from code_str                                                                                |

### Classes

| [`Annot`](_autosummary/sheet.ast_code_parsing.html.md#sheet.ast_code_parsing.Annot)(\*values)   |    |
|--------------------------------------------------------------------|----|

### *class* sheet.ast_code_parsing.Annot(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### sheet.ast_code_parsing.annotate_lines(code_str)

Generate (annotation, line) pairs where annotation indicates if the line is a (Annot).CODE, .COMMENT or .SPACE

```pycon
>>> from inspect import getsource
>>>
>>> lines_to_skip = len(annotate_lines.__doc__.split('\n')) + 1  # need this to avoid docs
>>> annotated_lines = annotate_lines(getsource(annotate_lines))
>>> for annot, line in list(annotated_lines)[lines_to_skip:]:
...     print(annot, line)
Annot.CODE     for line in code_str.splitlines():
Annot.CODE         m = line_starts_with_comment_re.match(line)
Annot.SPACE
Annot.COMMENT         # TODO: Consider using Pattern Matching when python 3.10 comes along
Annot.CODE         if m:
Annot.CODE             yield Annot.COMMENT, line
Annot.CODE         elif all_space.match(line):
Annot.CODE             yield Annot.SPACE, line
Annot.CODE         else:  # assume it's code and return (annotated) line as is
Annot.CODE             yield Annot.CODE, line
```

### sheet.ast_code_parsing.code_blocks(code_str, include_line_numbers=True)

Extract code blocks from code_str

* **Parameters:**
  **code_str** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – String containing valid python code
* **Returns:**
  A generator of valid python code blocks, extracted sequentially from code_str

```pycon
>>> code_str = '''
... def foo(a, b):
...     return a + b
...
... foo(
...     a=1,
...     b=2
... )
... '''
>>> blocks = list(code_blocks(code_str))
>>> len(blocks)
2
>>> lineno, block = blocks[0]
>>> lineno  # note that line numbers start at 1 (not like lists that start at 0)
2
>>> print(block)
def foo(a, b):
    return a + b
>>> lineno, block = blocks[1]
>>> lineno
5
>>> print(block)
foo(a=1, b=2)
```


# _autosummary/sheet.contents.html.md

# sheet.contents

Read the cells of ipynb notebooks and search them (one notebook, or a directory of them).

### Functions

| `default_src`()            |    |
|----------------------------|----|
| `get_byte_contents`([src]) |    |
| `text_for_cell`(cell)      |    |

### Classes

| [`SearchNotebooks`](_autosummary/sheet.contents.html.md#sheet.contents.SearchNotebooks)([src, n_hit_files, ...])      | Search notebooks under a directory.   |
|------------------------------------------------------------------------------------------------|---------------------------------------|
| [`SingleNotebookSearch`](_autosummary/sheet.contents.html.md#sheet.contents.SingleNotebookSearch)([src, n_hit_cells, ...]) | Search the cells of a notebook.       |

### *class* sheet.contents.SearchNotebooks(src=None, n_hit_files=10, n_hit_cells=10, \*, max_levels=None, tokenizer=<function camelcase_and_underscore_tokenizer>)

Bases: `SearchStore`

Search notebooks under a directory.

### *class* sheet.contents.SingleNotebookSearch(src=None, n_hit_cells=10, tokenizer=<function camelcase_and_underscore_tokenizer>)

Bases: `SearchStore`

Search the cells of a notebook. Defaults to current notebook (where-ever the instance is created)


# _autosummary/sheet.current_notebook.html.md

# sheet.current_notebook

Old code that was used to do things like get notebook lists, urls/rootdir thereof, kernel ids

### Functions

| [`first_server_found`](_autosummary/sheet.current_notebook.html.md#sheet.current_notebook.first_server_found)([server_filt])                       | Get the server specs (a dict) of the first server found (that matches the filter, if given).     |
|----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| [`get_path_of_current_notebook`](_autosummary/sheet.current_notebook.html.md#sheet.current_notebook.get_path_of_current_notebook)([kernel_id, ...])          | Get the local filepath of the current notebook, from within notebook.                            |
| [`notebook_dir_of_first_server_found`](_autosummary/sheet.current_notebook.html.md#sheet.current_notebook.notebook_dir_of_first_server_found)([server_filt])       | Notebook rootdir of the firtt server found (that matches the filter, if given)                   |
| [`url_token_and_notebook_dir_of_first_server_found`](_autosummary/sheet.current_notebook.html.md#sheet.current_notebook.url_token_and_notebook_dir_of_first_server_found)([...]) | Get the (url, token, notebook_dir) of the first server found (that matches the filter, if given) |

### sheet.current_notebook.first_server_found(server_filt=None)

Get the server specs (a dict) of the first server found (that matches the filter, if given).

### sheet.current_notebook.get_path_of_current_notebook(kernel_id=None, server_filt=None)

Get the local filepath of the current notebook, from within notebook.

### sheet.current_notebook.notebook_dir_of_first_server_found(server_filt=None)

Notebook rootdir of the firtt server found (that matches the filter, if given)

### sheet.current_notebook.url_token_and_notebook_dir_of_first_server_found(server_filt=None)

Get the (url, token, notebook_dir) of the first server found (that matches the filter, if given)


# _autosummary/sheet.util.html.md

# sheet.util

General utils

### Functions

| `code_snippets`(code_src[, token_to_group])   |    |
|-----------------------------------------------|----|
| `comment_or_other`(token)                     |    |


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-23 21:51 UTC** from commit edc3b77 on branch master, for **sheet 0.0.5** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.5) is behind the latest release on PyPI (0.0.6): `pip install sheet` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | edc3b77d7628a832274b8254c6d9fa19c8006d46 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/sheet      |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/sheet                                                              |
| Run          | 51446215668                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | edc3b77d7628a832274b8254c6d9fa19c8006d46 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #5b5e00                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.6, newer than the documented version (0.0.5).

## Reproduce

```bash
git clone https://github.com/thorwhalen/sheet && cd sheet
git checkout edc3b77d7628a832274b8254c6d9fa19c8006d46
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


