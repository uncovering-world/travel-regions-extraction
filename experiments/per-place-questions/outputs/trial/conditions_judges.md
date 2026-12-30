# Conditions for a judge

- You decide from a sheet of quotes; you look nothing up. Open only the files in your own folder: `page.md` (what counts) and `sheet.csv`. No web, no other folder, no project files, no memory of the subject: what the sheet does not say is not known.
- `sheet.csv`: `country,land,question,for_or_against,state,date,quote,address`. Two people collected the quotes separately; the same fact may stand twice in other words. `for_or_against` is their label, not a verdict: read the quote and judge it by the page. A quote may be about a neighbouring part; use it only if its words reach the land of the row.
- The parts "Finding" and "Searching" of the page were their work, not yours. Everything about what counts as running a land and as a claim is yours.
- Write `answers.csv` in your folder: `land,runs,claims,sure,why`, one row for each land of the sheet, in its order, with the name exactly as in the sheet. States as ISO 3166 codes of two letters; an authority without a code by its name with underscores; several separated by a space; `-` if nobody claims it besides whoever runs it; whoever runs the land is not repeated in `claims`. `why`: at most 30 words, with the years of the acts that you counted.
- Read the sheet in parts with a script, write with a script that quotes CSV correctly. Start no helpers. Put temporary files into your own folder.
- Report in at most 120 words: which words of the page left you undecided and for which lands the quotes were too thin.
