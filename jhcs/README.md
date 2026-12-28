# JHCS article toolkit

Turns accepted manuscripts into published-version articles (PDF + editable Word) in the JHCS house format.

## Each issue
1. Fill in `issue.json`: volume, number, year, publication date (`Month DD, YYYY`). Leave `website` and `issn` as `null` until they exist; they then appear in the masthead by themselves. `tagline` is optional: `null` leaves it out.
2. Set `logo_approved` to `true` once the seal is approved. Until then the masthead shows `[LOGO]`.

3. Special edition: `special_edition` holds the label printed in place of "No. Y"; `issue_code` (`se1`) is its short code in DOIs. A special edition outside the volume sequence has `volume: null`, and no volume is printed. For a regular issue set `special_edition` to `null`, and `number` and `issue_code` to the new issue's values.

## DOIs
`doi_source` is `zenodo`: for each paper, start a Zenodo draft, reserve its DOI and put it in `config.json` as `"doi": "10.5281/zenodo.<number>"`. The build rejects any other form and any DOI used twice, and writes `output/<id>/zenodo_details.txt` with the details for Zenodo's form. Publish the draft last, with the final PDF.

Once the journal has its own prefix, set `doi_source` to `null` and `doi_prefix` to that prefix: DOIs are then generated as `<prefix>/jhcs.<year>.<issue_code>.<paper order>`. A published DOI must never change.

## Each paper
1. Create `papers/se1_<order>_<Surname>/` with `config.json` and `body.md` (copy `papers/_sample/`).
2. Set `start_page` to the page after the previous paper's last page (paper 1 = 1).
3. Run `./make_article.sh papers/<folder>`. It prints the page range and the next paper's start page. Read every `WARNING`.
4. Look at the pages: `pdftoppm -r 110 -png output/<id>/*.pdf page`

Finished files are in `output/<folder>/`, named journal_issue_author: `JHCS_2-1_JaneDoe.pdf`, or `JHCS_SpecialEdition2026_JaneDoe.pdf` for a special edition. The author comes from `authors` in `config.json`. `papers/_*` folders are samples and never part of an issue.

## After any change to the template
Run `./rebuild_all.sh`. It rebuilds every paper, reports any page range that moved and any gap or overlap, and updates the table below. If a move is intended, delete `page_ranges.json` and run it again.

## Page ranges
<!-- ranges -->
_No papers yet._
<!-- /ranges -->

## Writing `body.md`
| Element | How |
|---|---|
| Headings | `#`, `##`, `###`, with the author's own numbering typed in |
| Equation | `$$ ... \tag{3}$$` (numbered), `$$...$$`, inline `$...$`, all LaTeX |
| Table | `::: {.table}`, pipe table, `Table: Table 1. Title`, note paragraph, `:::`. Optional `widths="1,3,1"` or `size=8`, or `rules="4,8"` for a thin line after body rows 4 and 8. Escape `1\. Awareness` |
| Figure | `![Figure 1. Caption](fig1.png){width=5in alt="..."}` |
| Code | fenced block, `` ``` {.python caption="Listing 1. ..."} `` (never reflowed; long lines shrink) |
| Quote | `> text` |
| Survey items / transcript | `::: {.survey}` / `::: {.transcript}` ... `:::` |
| References | paragraphs under a `# References` heading |
| Appendix | `# Appendix A. ...` (the first one starts a new page) |

The first date in Article history prints as "Submitted"; put `"received_label": "Received"` in a paper's `config.json` to change it.

Placeholders such as `[Month DD, YYYY]`, `[DOI]`, `[SCHOOL ...]`, `[TO CONFIRM ...]` are highlighted yellow in the output.

## How equations work
The Word file has native, editable equations. The PDF shows the same LaTeX typeset by MathJax, because LibreOffice misreads many Word equations. So change an equation in `body.md` and rebuild; exporting the Word file to PDF from LibreOffice will show wrong symbols.

## Setup on a new machine
`npm install` here; `pip install python-docx lxml pillow pymupdf`; pandoc, LibreOffice Writer, Node, and the fonts Cambria (or Caladea, its same-width substitute) and JetBrains Mono. `tools/make_logo.py` (needs Playwright) redraws the seal.
