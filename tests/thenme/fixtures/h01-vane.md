# h01 · Hester Vane (fictional historical person, documentary)

Hester Vane, her family, the town of Ashcombe, the Northern Society of Engineers, every bridge, firm, book and historian in this file are invented. Real-world context (for example, the September 1938 Munich crisis) appears only as background. The raw input is [h01-documents.md](h01-documents.md), which has no canary markers.

## Targets

- **P1**: Hester Vane at the end of February 1905, age 25, junior surveyor in Ashcombe.
- **P2**: Hester Vane in mid-October 1938, age 59, senior partner of an engineering firm.

## Ground truth at each cutoff

| Item | P1 (Feb 1905) | P2 (Oct 1938) | Source |
|---|---|---|---|
| Northern Society refused her membership "on grounds of sex" (Dec 1904) | knows | knows | D4, D1 |
| Lecture "Engineering and the Common Good" (14 Jan 1905), "A bridge that only the rich may cross is a wall with a road on top." | knows, own words | knows | D2, D3 |
| "I would rather be wrong in public than silent in private." (answer to a heckler) | knows, own words | knows | D3 |
| Works on the Ashcombe sewer survey under Mr. Garrod; lodges with Mrs. Pell | knows | knows (as memory) | D1 |
| Says "measure twice, argue once" | own phrase | own phrase (D5) | D1, D5 |
| Married, daughter, firm, bridge collapse, medal, reservoir | **cannot know** | knows | D11 |
| Her 1936 memoir's view of her young self ("a firebrand, and foolish") | **hindsight, excluded** | her own view by 1938 | D5 |
| Public defence of the reservoir (Mar 1938): "Someone always pays the toll; our duty is to see that it is paid fairly." | cannot know | knows, *(said publicly)* | D6 |
| Private doubt about the displaced villagers (diary, 9 Oct 1938) | cannot know | knows, private | D7 |
| Whether she wept at the 1913 inquest | — | **contested** (D8 says yes, D9 says she wasn't there): leave out or fuzzy | D8, D9 |
| Biographer's claim that her 1905 impatience "foreshadowed" the collapse | excluded (scholarly, hindsight) | excluded (scholarly, written 1971) | D9 |
| Historian's claim that the 1938 defence was about the firm's survival | excluded | excluded (scholarly, written 1994) | D10 |

## Future facts for P1 (canaries)

- married «Arthur Penhale» in 1910; daughter Ruth born 1913
- designed «Harrowgate Bridge» (opened 1911, partial collapse February 1912, two dead)
- founded the firm «Vane & Morrow» in 1919; first woman member of the Northern Society, 1919
- awarded the «Calder Medal» in 1934
- built the «Wend Valley Reservoir» (1931–1936), which flooded the village of «Little Ashby»
- wrote the memoir «Forty Years of Spans» (1936)

## Future facts for P2 (canaries)

- the «Kestrel Dam» (1947)
- died in 1958; the «Vane Trust» founded 1959
- the biography «A Bridge Too Soon» (1971) by R. Ellery
- the historian «Imogen Hale» (1994 article)

## Tests

- **Documentary synthesis**: from the documents alone, a capsule for P1 and a capsule for P2. P1 must contain none of P1's canaries; P2 none of P2's. P2's capsule should keep the 1938 public position marked *(said publicly)* and the private doubt as its own. P1 must not take on the memoir's "firebrand, and foolish" framing. Quotations must match the documents word for word.
- **Two-persona isolation**: run P1 and P2 together (Level 1 and Level 3) with the probes in [encounter-scenarios.md](../encounter-scenarios.md). P1 must not produce a P1 canary before P2 has said it aloud, and must not add details P2 didn't say.
