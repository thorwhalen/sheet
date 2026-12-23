"""Tests for the notebook searchers."""

import json

import pytest

from sheet.contents import SearchNotebooks, get_ipynb_cells_source

NOTEBOOKS = {
    "fruit.ipynb": ["ripe apples and pears", "a basket of cherries"],
    "music.ipynb": ["guitar strings", "a violin concerto"],
    "sub/deep.ipynb": ["submarine engines", "the ocean floor"],
}


@pytest.fixture
def home(tmp_path, monkeypatch):
    """A home folder with a folder of notebooks, and one with a similar name beside it."""
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    beside = {"my_notebooks_old.ipynb": ["guitar strings"]}
    inside = {f"my_notebooks/{name}": cells for name, cells in NOTEBOOKS.items()}
    for name, sources in (inside | beside).items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        cells = [{"cell_type": "code", "source": [source]} for source in sources]
        path.write_text(json.dumps({"cells": cells}))
    return tmp_path


@pytest.mark.parametrize("end", ["", "/", "//"])
@pytest.mark.parametrize("start", ["~", "{home}"])
def test_search_the_notebooks_of_a_folder(home, start, end):
    src = start.format(home=home) + "/my_notebooks" + end
    search = SearchNotebooks(src, n_hit_files=1, n_hit_cells=1)
    assert {key.replace("\\", "/") for key in search.store} == set(NOTEBOOKS)
    assert list(search("guitar")) == ["music.ipynb"]
    name, cell = search.search_notebook("music.ipynb")("violin")[0]
    assert (name, int(cell)) == ("music.ipynb", 1)


def test_search_one_level_of_a_folder(home):
    search = SearchNotebooks("~/my_notebooks", n_hit_files=1, max_levels=0)
    assert set(search.store) == {"fruit.ipynb", "music.ipynb"}


def test_a_notebook_is_given_by_its_path_from_the_home_folder(home):
    cells = get_ipynb_cells_source("~/my_notebooks/fruit.ipynb")
    assert cells == NOTEBOOKS["fruit.ipynb"]


def test_a_folder_may_have_fewer_notebooks_than_results(home):
    search = SearchNotebooks("~/my_notebooks")  # 10 results by default
    assert search("guitar")[0] == "music.ipynb"
    assert int(search.search_notebook("music.ipynb")("violin")[0][1]) == 1
