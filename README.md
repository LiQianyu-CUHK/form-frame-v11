# Form / Frame — v11 Public Research Showcase

The GitHub Pages edition of the preserved local **website_v11** student research demonstrator. This repository contains the publishable static site; it does not expose the local Python or Ollama services.

## What visitors can do

- Explore three **previously saved fictional briefs**, each with two creative directions and a five-frame storyboard.
- Compare production plans, factual references, assumptions and comprehension-testing questions.
- Export the saved examples as standalone HTML, a shot-list CSV or JSON; print HTML to PDF through the browser.
- Inspect 40 frozen creative-feature pairs, source advertisements, contradictory evidence and all 230 recorded video graphs.
- Read archived primary, sensitivity and leave-one-brand-out results.
- Explore the **previously computed** fixed-graph GNN pacing comparison.
- Switch the interface between English, Simplified Chinese and Traditional Chinese. The breakfast example includes saved English and Traditional Chinese draft translations; other examples retain their original Simplified Chinese copy and clearly state when a translation is unavailable.

## Deliberate limits of this public edition

**GitHub Pages is static hosting. This edition does not accept a new brief, generate a new creative proposal, translate on demand, or perform live GNN inference.** It does not substitute templates for generation or claim that an archived response was computed for a visitor. No visitor brief is transmitted to an AI provider.

The original local v11 remains the full application, with its Python backend and the installed Ollama writer. It has not been changed by publication.

The GNN is the frozen, validation-selected structural model. Historical graph predictions and fixed-graph feature sensitivity are distinct from the language model's creative drafting. New scripts have not been encoded as graphs or scored. Observed associations, model estimates and creative hypotheses are different kinds of evidence. The study does not establish causal lift, a winning creative recipe or robust GNN superiority. LOBO remains a secondary stress evaluation.

## Run the static edition locally

```sh
python3 -m http.server 8781 --bind 127.0.0.1
```

Open `http://127.0.0.1:8781/`. All assets and JSON are local to this repository. No installation, API key or model server is required.

## GitHub Pages

Publish the root of the `main` branch under **Settings → Pages → Deploy from a branch**. `.nojekyll` prevents Jekyll processing. All internal URLs are relative so the project also works under `https://USERNAME.github.io/REPOSITORY/`.

The root `index.html`, `research.html` and `model-case.html` are the three public entry points. `site-mode.js` connects the preserved interface to static JSON and supplies honest publication-mode text. `data/` includes archived public-facing research and the fictional saved examples only. Local runtime logs, credentials, visitor drafts and development screenshots are excluded.

## Rebuild from the preserved project

Using the original project's Python environment:

```sh
/usr/local/bin/python3 -B tools/export_pages.py --source ../website_v11
```

The exporter checks that the source files remain unchanged and records their SHA-256 digests in `source_manifest.sha256.json`. It copies archived research and saved fictional examples; it performs no training, generation, tuning, new combination search or model selection.

Original advertising links and annotations identify their sources. Source-ad videos and third-party advertising artwork are not hosted here. The diagrams in the interface are original schematic illustrations. The research is a student demonstration based on the 23 November 2026 data snapshot.
