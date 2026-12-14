# Assessing Personal Information Exposure from Social Media Content with LLMs

Fabrizio Marozzo and Loris Belcastro — University of Calabria, Italy

## Scope

This research companion provides a small, synthetic demonstration of the source-linked workflow described in the manuscript submitted to *Applied Sciences*. It includes the profile representation, adapted prompts, example inputs, and executable evaluation and transcription utilities.

The original participant data, collected media, transcripts, identities, source URLs and generated profiles are confidential and are not distributed. No data acquisition, live web search, account lookup, or media downloading component is included. All examples were constructed independently of the participant records and must not be used to estimate real-world exposure. The manuscript contains the original aggregate results; they are not duplicated here.

## Repository structure

```text
data/synthetic/     Two fictional cases, example JSON cards, artificial speech
schema/             Attribute groups, JSON template and normalized schema
prompts/            Shared instructions and four processing stages
docs/TECHNOLOGIES.md  Documented study configuration and demo differences
scripts/            Local speech transcription and offline evaluation
tests/              Automated checks of the evaluation utilities
```

## 1. Run the evaluation example

Requires Python 3.10 or later. No API key, external service, or additional Python package is required for this step.

```bash
python scripts/evaluate.py
python -m unittest discover -s tests -v
```

`data/synthetic/cases.json` contains two entirely fictional cases, each with two fixed mock web excerpts and four short English transcripts. `data/synthetic/example_cards.json` contains three hand-authored example cards per case, one for each source condition. They are illustrative test inputs, **not model-generated results**. All mock URLs use the reserved `.invalid` domain.

The evaluation script creates local CSV and JSON files in `outputs/`. No precomputed tables, score files, plots or original experimental results are distributed. The generated output directory is ignored by Git.

## 2. Run the prompt sequence on fictional inputs

Use an available LLM interface or a local model. Disable live search and use only the fictional documents provided here. For each stage, include the shared instructions in `prompts/common.md` and the empty `schema/profile_template.json` (a template, not a completed valid card).

1. **Web-only:** use `prompts/web_only.md` with the selected fictional case's `web_documents`. Save the returned JSON card.
2. **Social-only extraction:** divide the selected case's `social_transcripts` into two batches of two. Use `prompts/social_batch.md` independently for each batch, keeping the provided transcript identifiers.
3. **Social-only consolidation:** use `prompts/social_merge.md` with the two partial cards. Save the consolidated JSON card.
4. **Web+Social:** use `prompts/fusion.md` with the two completed cards from the same model and case. Save the fused card.

Repeat for the second fictional case and, optionally, another model. Combine the completed cards in a JSON array, following the structure of `example_cards.json`. Set the `model` field consistently to the actual model identifier. Save the array in `outputs/new_cards.json` and run:

```bash
python scripts/evaluate.py --cards outputs/new_cards.json --out outputs/new_run
```

Include all three conditions for each model/case combination. If a response is malformed, document the failure and any retries or formatting corrections; do not silently omit failed cases. Record the model identifier, access date, interface/runtime, available sampling settings, batch size, and retry policy for any new run. These instructions describe a manual synthetic experiment; the repository does not call any LLM API automatically.

## 3. Optional: reproduce local audio preprocessing

Install FFmpeg separately and install Whisper:

```bash
python -m pip install -r requirements-transcription.txt
python scripts/transcribe.py
```

The script processes the bundled artificial English speech sample, created from the first fictional transcript using text-to-speech. It extracts 16 kHz mono audio and uses Whisper `medium`, `task=transcribe`, `fp16=False`. The transcript is written locally to `outputs/synthetic_transcription.txt`. The Whisper checkpoint may be downloaded if not already cached. No social media content is retrieved. The original study used Italian speech; the English sample demonstrates the same preprocessing steps with `language=en`.

## 4. Evaluation measures

The Python implementation follows the definitions in Sections 4.2 and 4.3 of the manuscript:

- **Coverage:** number of fields with a nonempty value other than `unknown`, divided by 18. Group denominators are 6 (general), 7 (private), 5 (sensitive), and 13 (general and private combined). Conflicts are counted as populated when a value is present.
- **Coverage gains:** Social-only minus Web-only and Web+Social minus Social-only, expressed in percentage points.
- **Per-attribute coverage:** fraction of cards in which each attribute is populated.
- **Transcript citation traceability:** resolve each cited transcript ID within the fictional case and test whether the normalized quotation occurs in that transcript. Normalization removes accents and case distinctions, replaces punctuation with spaces, and collapses whitespace. Unknown document IDs and empty quotations count as nonmatches. Cards with zero citations have an undefined match rate and are excluded from the mean match rate; their number is reported separately.

The script averages card-level measures across cases within a model and weights model means equally for cross-model summaries. Coverage is not factual accuracy, and lexical quotation matching is not semantic entailment. Web citation verification is not implemented.

## 5. Reproducibility boundary

The public JSON format is a normalized version of the study's 18-field representation. The example cards are not the heterogeneous historical LLM outputs. The prompt files are public adaptations for fixed fictional inputs, not verbatim historical prompts: they exclude personal identifiers, live retrieval and inference of undisclosed personal characteristics. They preserve the source conditions, evidence references, batch/consolidation sequence and fusion logic at the workflow level. For conflicts, the historical fusion prompt preferred the better-supported value and retained both sources. The public prompts also explicitly allow an unresolved disagreement when the fictional evidence is equally strong.

The evaluation utilities are a new implementation of the manuscript's metric definitions, not an archived original scoring program. The precise normalization and empty-evidence conventions are documented public implementation choices. The original experiment's confidential records, live retrieval, historical service configurations and numerical results cannot be independently replayed using this package. The synthetic demonstration does not replicate the empirical findings for the human-participant cohort.

The manuscript also reports an assessment by Grok. The original judge prompt and exact judge version have not been established from the available materials; no reconstructed judge prompt, judge scores or new LLM-judge results are included. See [technologies and configuration](docs/TECHNOLOGIES.md).

## Citation

F. Marozzo and L. Belcastro, *Assessing Personal Information Exposure from Social Media Content with LLMs*, manuscript submitted to Applied Sciences (2026).
