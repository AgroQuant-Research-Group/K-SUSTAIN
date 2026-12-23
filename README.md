# K-SUSTAIN

**Temporal Sustainability of Agricultural Management Zones**  
**Temporal Management Class Explorer**

K-SUSTAIN Open is an independent, bilingual scientific software demonstration for exploring how illustrative differences between adjacent agricultural management classes can be displayed across harvest events. The initial release uses invented synthetic records for education and interface demonstration only.

> **Synthetic data only.** The included `SYN-A`, `SYN-B`, and `SYN-C` records are invented independently and do not correspond to real fields. They are not empirical evidence, scientific results, or management recommendations.

## User manuals

- [English user manual (PDF)](docs/USER_MANUAL_EN.pdf)
- [Manual de usuario en español (PDF)](docs/USER_MANUAL_ES.pdf)
- [English manual source](docs/USER_MANUAL_EN.md)
- [Fuente del manual en español](docs/USER_MANUAL_ES.md)

## Features in version 0.1.0

- Dark bilingual Streamlit interface with English and Spanish labels.
- Overview of synthetic demonstration records.
- Population Explorer for invented harvest-event records.
- Contrast Dynamics with separate grouped adjacent-pair bars, a zero reference, and positive, zero, and negative examples.
- Download button for the complete synthetic CSV.
- Prospective Example for selecting a synthetic later event.
- My Data for basic CSV schema validation and an in-session preview.
- Reproducibility page describing the demonstration protocol and limits.

The app does not estimate statistical uncertainty, perform validated scientific inference, fit a historical model, or provide agronomic recommendations. My Data is a schema check and preview, not a general scientific processing engine.

## Development checks

```bash
python -m pip install -r requirements-dev.txt
pytest
cffconvert --validate --infile CITATION.cff
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Choose a language from the selector at the top of the app. The synthetic CSV is in [`data/synthetic_demo.csv`](data/synthetic_demo.csv).

## Privacy

The bundled records are synthetic and contain no coordinates, maps, commercial yield records, or empirical study findings. In local use, uploaded CSV data are read in memory by the current app session and are not transmitted or written to disk by this app. In a remote deployment, the upload is sent to the server running Streamlit; the app does not write it to disk, but the host, network, or deployment may apply its own logging, access, and retention controls. Review those controls before uploading confidential data.

## Citation and license

See [`CITATION.cff`](CITATION.cff) for citation metadata and [`LICENSE`](LICENSE) for license terms.
