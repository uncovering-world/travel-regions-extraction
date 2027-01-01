"""Step 2: the lists of others become rows, and none of them is lost (process/2-lists.py). Nothing is fetched here."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("lists", Path(__file__).parents[1] / "process" / "2-lists.py")
lists = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lists)

PAGE = """<div><p>Opening words.<link rel="x"/></p>
<h2>Ongoing disputes</h2><h3>Africa</h3>
<table class="sortable autocollapse"><tr><th>Land</th><th>Parties</th></tr>
<tr><td>Orsa<sup class="reference">[1]</sup></td><td rowspan="2">Ruritania<br/>Graustark</td></tr>
<tr><td>Karsk</td></tr></table>
<h2>Current claims</h2><p>General words.</p><h3>Bir Something</h3><p>Nobody wants it.</p>
<h2>Current zones</h2><ul><li>Zone A<ul><li>its part</li></ul></li><li>Zone B</li></ul>
<h2>References</h2><ul><li>A book</li></ul></div>"""


def test_rows_of_tables_keep_cells_that_reach_down():
    assert lists.entries(PAGE, "^ongoing") == [("Ongoing disputes > Africa", "Orsa | Ruritania Graustark"),
                                               ("Ongoing disputes > Africa", "Karsk | Ruritania Graustark")]


def test_items_and_chapters_without_a_list():
    assert [t for _, t in lists.entries(PAGE, "^current zones")] == ["Zone A; its part", "Zone B"]
    assert [t for _, t in lists.entries(PAGE, "^current claims")] == ["Bir Something | Nobody wants it."]


def test_the_apparatus_is_left_out():
    assert not any("book" in t for _, t in lists.entries(PAGE, ""))


def test_every_row_is_accounted_for():
    rows = [{"list": "disputes", "row": str(n)} for n in (1, 2, 3)]
    places = [{"found_in": "disputes:1,2 parts"}]
    assert lists.unused(rows, places, [{"list": "disputes", "row": "3", "reason": "settled in 1950"}]) == []
    assert len(lists.unused(rows, places, [])) == 1
    assert len(lists.unused(rows, places, [{"list": "disputes", "row": "9", "reason": ""}])) == 3
