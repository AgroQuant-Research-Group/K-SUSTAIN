# K-SUSTAIN Open — User Manual

**Temporal Sustainability of Agricultural Management Zones**  
Version 0.1.0 · English edition

> **Demonstration data only.** Every record in this manual and in the bundled CSV is synthetic and educational. `SYN-A`, `SYN-B`, and `SYN-C` are invented examples with no correspondence to a real field. The displayed values are not observations or scientific findings.

## How to read the screenshots

Each screenshot shows the Open application. **Marker 1** points to the module to open in the left menu. **Marker 2** outlines the area to inspect or use after opening it. Some page content extends below the visible area; scroll when the instructions say to do so. The top language selector switches between English and Spanish.

## 1. Overview

![Overview screen: marker 1 opens Overview and marker 2 highlights the synthetic summary.](manual_assets/overview_en.png)

**What you see.** The page introduces the question, labels the app as a synthetic demonstration, and distinguishes harvest-event positions from unique field–event combinations. With the bundled data it reports 3 temporal positions and 9 field–event combinations. It also shows the number of synthetic fields, records, and illustrative classes.

**Try it.** Open Overview with marker 1. Read the synthetic-data banner and note, then compare the three class lines across harvest events. These values are for interface demonstration only; they do not estimate persistence or support statistical inference.

## 2. Population Explorer

![Population Explorer: marker 1 opens the module and marker 2 highlights the field selector, chart, and table.](manual_assets/population_en.png)

**What you see.** The selector contains invented IDs such as `SYN-A`, `SYN-B`, and `SYN-C`. The chart shows illustrative yield values by harvest event and class; the table lists the corresponding synthetic campaign, crop, area, class, and value. The **Download synthetic CSV** button saves the complete bundled example.

**Try it.** Open Population Explorer, choose `SYN-A`, and inspect the three events. Then choose `SYN-B` and observe that its illustrative records contain two classes. Use the table to distinguish a harvest event from a campaign label. No location or map is used.

## 3. Contrast Dynamics

![Contrast Dynamics: marker 1 opens the module and marker 2 highlights the synthetic field selector, chart, and table.](manual_assets/contrasts_en.png)

**What you see.** The chart groups separate bars by adjacent class pair at each harvest-event position. Its vertical scale includes a horizontal zero reference. The table labels each synthetic difference as positive, zero, or negative. These labels describe the sign of an illustrative quantity only.

**Try it.** Open Contrast Dynamics; `SYN-C` is selected to demonstrate all three signs. At Event 1, pairs 1→2 and 2→3 are +1 and +2. At Event 2 they are 0 and +1. At Event 3 they are −1 and +2. The grouped bars keep the two contrasts separate. Select `SYN-A` to see an all-positive example. These synthetic signs are not statistical support states and do not represent empirical persistence, loss of support, or inversion.

## 4. Prospective Example

![Prospective Example: marker 1 opens the module and marker 2 highlights the field and harvest-event controls.](manual_assets/prospective_en.png)

**What you see.** A selected synthetic field and harvest event determine which rows are shown. This provides a simple example of looking at one later event after choosing a field.

**Try it.** Open Prospective Example, select `SYN-A`, and choose Event 3. Compare the displayed class values with earlier events using Population Explorer. This is not a calibrated prospective validation: the application does not fit a historical model or estimate out-of-sample risk.

## 5. My Data

![My Data: marker 1 opens the module and marker 2 highlights the CSV schema and upload/preview area.](manual_assets/mydata_en.png)

**What you see.** This page states the required CSV columns: `field_code`, `harvest_event`, `campaign`, `crop`, `area_ha`, `class_id`, and `yield_value`. The uploader performs a basic schema and positive-area check, then previews the uploaded rows in the current app session.

**Try it.** Open My Data and read the required schema before selecting a CSV. For a safe example, download the bundled synthetic CSV from Population Explorer or use the table preview. In local use, this app reads uploaded content in the current session and does not transmit or save it. In a remote deployment, the uploaded file is sent to the server running Streamlit; the app code does not save it, but the host, network, or deployment configuration may have its own logging, access, or retention. Do not upload confidential data to an unreviewed deployment. This page does not calculate scientific results.

## 6. Reproducibility

![Reproducibility: marker 1 opens the module and marker 2 highlights the protocol and limitations.](manual_assets/repro_en.png)

**What you see.** The page summarizes the illustrative difference used in the display and lists the limitations of this initial Open version.

**Try it.** Open Reproducibility and review the protocol and limitations. The app uses invented records only; it does not include maps, coordinates, empirical data, uncertainty estimates, validated inferential procedures, or agronomic recommendations.

## Example walkthrough: SYN-C

`SYN-C` is an invented demonstration ID in the bundled synthetic CSV, with values chosen to show positive, zero, and negative adjacent differences. Start in Population Explorer to inspect its event rows, open Contrast Dynamics to see each adjacent pair plotted separately against the zero line, and finish in Prospective Example to display Event 3. This walkthrough demonstrates navigation and display behavior only. It has no relationship to a real lot, farm, producer, or research result.

## Scope and privacy

K-SUSTAIN Open 0.1.0 is a bilingual interface demonstration. Its bundled data are independently invented for education and software demonstration. No real agricultural records, spatial information, field maps, or unpublished study findings are included. My Data provides only a basic CSV schema check and preview; it is not a general scientific processing engine. Local and remote deployments have different data-transfer boundaries, as described above. The software makes no causal claims or management recommendations.

## Getting help

For installation and scope, see the [English README](../README.md). For Spanish, see [README_ES](../README_ES.md). The source CSV is available at [`data/synthetic_demo.csv`](../data/synthetic_demo.csv).
