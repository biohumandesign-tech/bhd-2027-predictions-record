# BHD 2027 Predictions Record: open verification kit

[![verify](https://github.com/biohumandesign-tech/bhd-2027-predictions-record/actions/workflows/verify.yml/badge.svg)](https://github.com/biohumandesign-tech/bhd-2027-predictions-record/actions/workflows/verify.yml)

A frozen record of nine predictions for 2027, produced by a fixed method (the vote of four systems: I Ching, Ifá, astrology and BaZi) under rules fixed on 18 November 2026, before any result was known. The record was sealed with OpenTimestamps on 7 December 2026. The answers are to be filled in on **2 January 2028**, with the same sources and the same rules.

The method was first tested on 2000-2026 questions: **37 of 70** for the method against **38 of 70** for a fixed guess. Superiority over the fixed guess was not demonstrated. The 2027 record exists to test it going forward, in the open.

## What is here

| Path | Content |
|---|---|
| `docs/BHD_2027_predictions_record.md` | The sealed record: frozen predictions and the symbolic readings of the year (verbatim) |
| `docs/BHD_2027_predictions_record.md.ots` | OpenTimestamps proof (confirmed in Bitcoin, block 979096) |
| `data/predictions_2027.csv` | The nine questions as a table, with an empty column for the 2028 answers. It repeats the table of the sealed record; the sealed file prevails |
| `SHA256SUMS.txt` | SHA-256 of the sealed record |
| `scripts/` | Verification scripts (Python 3, standard library only) |

## Run it

```bash
python3 scripts/verify_hashes.py       # SHA-256 of the sealed record
python3 scripts/verify_ots_digest.py   # the .ots refers to exactly that file
python3 scripts/check_table.py         # the CSV repeats the table of the sealed record
```

The Bitcoin attestation itself is checked by dropping the record and its `.ots` on <https://opentimestamps.org>, or with the `ots verify` client.

## Records and links

- Zenodo: <https://doi.org/10.5281/zenodo.24911819>
- OSF pre-registration: <https://osf.io/sgnxe/>
- Article: <https://biohumandesign.com/en/2027-predictions>
- Author: Mário Luís Borges Feijoca, ORCID <https://orcid.org/0009-0007-8234-0488>
- Project: <https://biohumandesign.com>

## Collaboration

The author is available to collaborate and to open further tests of the method that members of the research community may propose. Contact through <https://biohumandesign.com>.

## AI assistance

Parts of this repository were produced with AI assistance, under directives given by the author and with human review.

## Licence

Scripts: MIT (`LICENSE`). Data and documents: CC BY 4.0 (`LICENSE-DATA.md`). To cite, see `CITATION.cff`.
