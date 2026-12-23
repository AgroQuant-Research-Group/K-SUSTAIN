import sys
import ast
import subprocess
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ksustain.metrics import adjacent_contrasts, count_events, validate_csv


def demo_data():
    return pd.read_csv(ROOT / "data" / "synthetic_demo.csv")


def test_bundled_data_is_synthetic_and_counts_are_distinct():
    data = demo_data()
    assert data.field_code.str.startswith("SYN-").all()
    assert data.select_dtypes("number").notna().all().all()
    counts = count_events(data)
    assert counts == {"positions": 3, "field_event_combinations": 9}


def test_synthetic_contrast_values_include_positive_zero_and_negative():
    data = demo_data().query("field_code == 'SYN-C'")
    contrasts = adjacent_contrasts(data)
    observed = {
        (int(row.event), row.contrast): (float(row.difference), row.state)
        for row in contrasts.itertuples()
    }
    assert observed == {
        (1, "1 → 2"): (1.0, "positive"),
        (1, "2 → 3"): (2.0, "positive"),
        (2, "1 → 2"): (0.0, "zero"),
        (2, "2 → 3"): (1.0, "positive"),
        (3, "1 → 2"): (-1.0, "negative"),
        (3, "2 → 3"): (2.0, "positive"),
    }


def test_csv_validation_checks_columns_and_positive_numeric_area():
    valid = demo_data().head(3).copy()
    assert validate_csv(valid)
    assert not validate_csv(valid.drop(columns="campaign"))
    invalid_area = valid.copy()
    invalid_area.loc[invalid_area.index[0], "area_ha"] = 0
    assert not validate_csv(invalid_area)
    invalid_area["area_ha"] = invalid_area["area_ha"].astype(object)
    invalid_area.loc[invalid_area.index[0], "area_ha"] = "not-a-number"
    assert not validate_csv(invalid_area)


def test_every_module_renders_in_both_languages():
    for lang in ("en", "es"):
        for page in ("overview", "population", "contrasts", "prospective", "mydata", "repro"):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
            app.session_state["ks_lang"] = lang
            app.session_state["ks_page"] = page
            app.run()
            assert not app.exception, (lang, page, app.exception)


def test_translation_dictionaries_have_unique_keys():
    tree = ast.parse((ROOT / "app.py").read_text(encoding="utf-8"))
    translation = next(
        node.value for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "T" for target in node.targets)
    )
    for language in translation.values:
        keys = [key.value for key in language.keys if isinstance(key, ast.Constant)]
        assert len(keys) == len(set(keys))


def test_overview_shows_positions_and_field_event_combinations():
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
    app.session_state["ks_page"] = "overview"
    app.run()
    metrics = {metric.label: metric.value for metric in app.metric}
    assert metrics["Harvest-event positions"] == "3"
    assert metrics["Field-event combinations"] == "9"


def test_population_page_exposes_synthetic_csv_download():
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
    app.session_state["ks_page"] = "population"
    app.run()
    downloads = app.get("download_button")
    assert len(downloads) == 1
    assert downloads[0].proto.label in {"Download synthetic CSV", "Descargar CSV sintético"}
    assert "/mock/media/" in downloads[0].proto.url


def test_manual_sources_and_synthetic_screenshots_are_complete():
    for lang in ("EN", "ES"):
        manual = ROOT / "docs" / f"USER_MANUAL_{lang}.md"
        pdf = ROOT / "docs" / f"USER_MANUAL_{lang}.pdf"
        assert manual.is_file() and pdf.is_file()
        source = manual.read_text(encoding="utf-8")
        keyword = "synthetic" if lang == "EN" else "sintéticos"
        assert "SYN-C" in source and keyword in source.casefold()
        for page in ("overview", "population", "contrasts", "prospective", "mydata", "repro"):
            assert (ROOT / "docs" / "manual_assets" / f"{page}_{lang.lower()}.png").is_file()


def test_citation_validates_and_mit_holder_is_confirmed():
    citation = ROOT / "CITATION.cff"
    cffconvert = Path(sys.executable).with_name("cffconvert.exe" if sys.platform == "win32" else "cffconvert")
    result = subprocess.run(
        [str(cffconvert), "--validate", "--infile", str(citation)],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "valid according to schema version 1.2.0" in result.stdout
    cff = citation.read_text(encoding="utf-8")
    assert "Jaime Andrés" in cff
    assert "https://orcid.org/0000-0002-0558-6114" in cff
    assert "https://github.com/AgroQuant-Research-Group/K-SUSTAIN" in cff
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert license_text.startswith("MIT License\n\nCopyright 2026 Jaime Andrés Vega Becerra\n")
    assert "THE SOFTWARE IS PROVIDED “AS IS”" in license_text
