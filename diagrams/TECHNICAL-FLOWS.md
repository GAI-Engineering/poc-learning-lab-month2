# Technical Flows — POC Learning Lab, Month 2
▸ GAI OBSERVE LLC · POC LEARNING LAB — Month 2 (POCs 07–12), execution order
*These flows show what RUNS, in what order (execution). Design rule
for the whole lab: the shortest honest pipeline — one pass, no hidden
state, standard library only.*

**Version of record:** each POC notebook embeds its execution flow and
names this file as the version of record. The Mermaid block in each
section below is identical, byte for byte, to the block in that POC's
notebook (section 2, "How it is built").

**Visual standard (all lab flows):** left-to-right —
execution reads across the page, not down its margin; generous
spacing (node 28 / rank 44) so no label touches its neighbour; a
label budget of two short lines per node, the step number first;
one palette — navy = start/deliverable · teal = process · gold =
decision · strong teal = the headline step · rose = the stopped
path. Start and end nodes are rounded; decisions are diamonds with
the test only, never a paragraph.

**Mode:** every POC below is INTERIM — a scripted demonstration on
synthetic data, labelled ILLUSTRATIVE. See `ROADMAP.md`.

## 07 · layers.py — execution order
```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 44, "padding": 12}}}%%
flowchart LR
    A(["1 · Load scene<br/>8 items · data/scenes.json"]):::io --> B["2 · Semantic<br/>class per item"]:::proc
    B --> C["3 · Instance<br/>counted + log check"]:::proc
    C --> D["4 · Relations<br/>the scene graph"]:::proc
    D --> E{"5 · Reading<br/>< 0.60?"}:::decision
    E -->|yes| F["6 · Appeal pass<br/>second reading"]:::proc
    E -->|no| G(["7 · Inventory<br/>+ flags, per item"]):::metric
    F -->|confirmed| G
    F -->|still weak| H["ESCALATED<br/>to a human officer"]:::warn
    classDef io fill:#1A1A2E,stroke:#C9A227,stroke-width:2px,color:#FFFFFF;
    classDef proc fill:#E6F4F6,stroke:#1B9AAA,stroke-width:1.5px,color:#123B40;
    classDef decision fill:#FBF3D9,stroke:#C9A227,stroke-width:2px,color:#5A4A00;
    classDef warn fill:#FBE9E7,stroke:#C1666B,stroke-width:1.5px,color:#6E2B26;
    classDef metric fill:#1B9AAA,stroke:#146B76,stroke-width:2px,color:#FFFFFF;
```
Simplicity notes: one pass over 8 items in three layers; the appeal
pass re-reads only items under the 0.60 threshold, so depth is spent
where the first reading is weak and nowhere else.

## 08 · navigator.py — execution order
```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 44, "padding": 12}}}%%
flowchart LR
    A(["1 · Load cases<br/>4 · data/cases.json"]):::io --> B{"2 · Request<br/>> 30 days old?"}:::decision
    B -->|yes| X["STALE REFUSED<br/>turn 0"]:::warn
    B -->|no| C["3 · Collect fields<br/>one question at a time"]:::proc
    C --> D{"4 · Human asked?<br/>or budget hit?"}:::decision
    D -->|human| H["HANDOFF<br/>to a caseworker"]:::warn
    D -->|budget| K["CAP_TURNS<br/>session closed"]:::warn
    D -->|neither| E{"5 · All fields<br/>AND signal?"}:::decision
    E -->|yes| F(["6 · NAVIGATION COMPLETE<br/>typed signal"]):::metric
    E -->|no| C
    classDef io fill:#1A1A2E,stroke:#C9A227,stroke-width:2px,color:#FFFFFF;
    classDef proc fill:#E6F4F6,stroke:#1B9AAA,stroke-width:1.5px,color:#123B40;
    classDef decision fill:#FBF3D9,stroke:#C9A227,stroke-width:2px,color:#5A4A00;
    classDef warn fill:#FBE9E7,stroke:#C1666B,stroke-width:1.5px,color:#6E2B26;
    classDef metric fill:#1B9AAA,stroke:#146B76,stroke-width:2px,color:#FFFFFF;
```
Simplicity notes: the stale gate runs before turn one; the turn budget
is enforced inside the loop, and completion needs every required
field AND the typed signal — four sessions, four typed exits.

## 09 · fault_harness.py — execution order
```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 44, "padding": 12}}}%%
flowchart LR
    A(["1 · Load scenarios<br/>5 · data/scenarios.json"]):::io --> B["2 · Inject the fault<br/>broken run"]:::proc
    B --> C["3 · Read the transcript<br/>diagnose from it alone"]:::proc
    C --> D["4 · Apply ONE<br/>prevention rule"]:::proc
    D --> E["5 · Fixed run<br/>same code, rule on"]:::proc
    E --> F(["6 · One table<br/>turns + typed exits x10"]):::metric
    classDef io fill:#1A1A2E,stroke:#C9A227,stroke-width:2px,color:#FFFFFF;
    classDef proc fill:#E6F4F6,stroke:#1B9AAA,stroke-width:1.5px,color:#123B40;
    classDef decision fill:#FBF3D9,stroke:#C9A227,stroke-width:2px,color:#5A4A00;
    classDef warn fill:#FBE9E7,stroke:#C1666B,stroke-width:1.5px,color:#6E2B26;
    classDef metric fill:#1B9AAA,stroke:#146B76,stroke-width:2px,color:#FFFFFF;
```
Simplicity notes: each fault runs twice, broken then fixed, on the
same code with exactly one prevention rule switched on; diagnosis
reads the transcript alone.

## 10 · calibration.py — execution order
```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 44, "padding": 12}}}%%
flowchart LR
    A(["1 · Load claims<br/>20 · data/cases.json"]):::io --> B["2 · Bucket by<br/>stated confidence"]:::proc
    B --> C["3 · Compare with<br/>labelled ground truth"]:::proc
    C --> D{"4 · Degraded or<br/>second reading disagrees?"}:::decision
    D -->|yes| H["ESCALATED<br/>to a nurse"]:::warn
    D -->|no| E(["5 · Claim stands<br/>+ calibration table"]):::metric
    classDef io fill:#1A1A2E,stroke:#C9A227,stroke-width:2px,color:#FFFFFF;
    classDef proc fill:#E6F4F6,stroke:#1B9AAA,stroke-width:1.5px,color:#123B40;
    classDef decision fill:#FBF3D9,stroke:#C9A227,stroke-width:2px,color:#5A4A00;
    classDef warn fill:#FBE9E7,stroke:#C1666B,stroke-width:1.5px,color:#6E2B26;
    classDef metric fill:#1B9AAA,stroke:#146B76,stroke-width:2px,color:#FFFFFF;
```
Simplicity notes: the data file is the single source; the escalation
rule is applied per claim before any summary is drawn, so the
calibration table never hides an escalated claim.

## 11 · production_service.py — execution order
```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 44, "padding": 12}}}%%
flowchart LR
    A(["1 · Load requests<br/>5 · data/requests.json"]):::io --> B["2 · Fresh team<br/>built per request"]:::proc
    B --> C["3 · Stream attempts<br/>ERROR / EMPTY / SUCCESS"]:::proc
    C --> D{"4 · Signal or<br/>9-turn cap?"}:::decision
    D -->|signal| E(["5 · Session logged<br/>turns · time · cost · exit"]):::metric
    D -->|cap| H["CAP_TURNS<br/>budget breaker fired"]:::warn
    H --> E
    classDef io fill:#1A1A2E,stroke:#C9A227,stroke-width:2px,color:#FFFFFF;
    classDef proc fill:#E6F4F6,stroke:#1B9AAA,stroke-width:1.5px,color:#123B40;
    classDef decision fill:#FBF3D9,stroke:#C9A227,stroke-width:2px,color:#5A4A00;
    classDef warn fill:#FBE9E7,stroke:#C1666B,stroke-width:1.5px,color:#6E2B26;
    classDef metric fill:#1B9AAA,stroke:#146B76,stroke-width:2px,color:#FFFFFF;
```
Simplicity notes: a fresh team per request, discarded after it; every
session ends on the signal or the cap, and each one leaves a log row
with turns, time, cost and exit.

## 12 · intake.py — execution order
```mermaid
%%{init: {"flowchart": {"nodeSpacing": 28, "rankSpacing": 44, "padding": 12}}}%%
flowchart LR
    A(["1 · Load letters<br/>3 · data/letters.json"]):::io --> B["2 · Extract fields<br/>region + quote per field"]:::proc
    B --> C{"3 · All 5 fields<br/>found?"}:::decision
    C -->|no| H["HELD INCOMPLETE<br/>never guessed"]:::warn
    C -->|yes| D["4 · Propose specialty<br/>+ first slot"]:::proc
    D --> E{"5 · Human staff<br/>confirm / correct / hold"}:::decision
    E --> F(["6 · Audit transcript<br/>proposal + decision on record"]):::metric
    classDef io fill:#1A1A2E,stroke:#C9A227,stroke-width:2px,color:#FFFFFF;
    classDef proc fill:#E6F4F6,stroke:#1B9AAA,stroke-width:1.5px,color:#123B40;
    classDef decision fill:#FBF3D9,stroke:#C9A227,stroke-width:2px,color:#5A4A00;
    classDef warn fill:#FBE9E7,stroke:#C1666B,stroke-width:1.5px,color:#6E2B26;
    classDef metric fill:#1B9AAA,stroke:#146B76,stroke-width:2px,color:#FFFFFF;
```
Simplicity notes: a letter missing any required field proposes
nothing; every proposal waits for a human decision, and extraction,
proposal and decision sit in one audit transcript.
