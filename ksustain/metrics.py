"""Descriptive calculations for invented demonstration records."""

import pandas as pd


CSV_COLUMNS = {
    "field_code", "harvest_event", "campaign", "crop",
    "area_ha", "class_id", "yield_value",
}


def count_events(frame: pd.DataFrame) -> dict[str, int]:
    """Count time positions separately from unique field–event combinations."""
    return {
        "positions": int(frame["harvest_event"].nunique()),
        "field_event_combinations": int(
            frame[["field_code", "harvest_event"]].drop_duplicates().shape[0]
        ),
    }


def adjacent_contrasts(frame: pd.DataFrame) -> pd.DataFrame:
    """Return every adjacent class difference for each event in one field."""
    wide = frame.pivot_table(
        index="harvest_event", columns="class_id", values="yield_value", aggfunc="mean"
    ).sort_index()
    rows = []
    classes = list(wide.columns)
    for event, row in wide.iterrows():
        for left, right in zip(classes[:-1], classes[1:]):
            difference = float(row[right] - row[left])
            state = "positive" if difference > 0 else "negative" if difference < 0 else "zero"
            rows.append({
                "event": int(event),
                "contrast": f"{left} → {right}",
                "difference": difference,
                "state": state,
            })
    return pd.DataFrame(rows, columns=["event", "contrast", "difference", "state"])


def validate_csv(frame: pd.DataFrame) -> bool:
    """Check the required columns and that all area values are positive numbers."""
    if not CSV_COLUMNS.issubset(frame.columns):
        return False
    area = pd.to_numeric(frame["area_ha"], errors="coerce")
    return bool(area.notna().all() and area.gt(0).all())
