# Site structure & why — step427.github.io/dadhax-reels

Built 2026-08-08. Read this before redesigning anything; every choice here is a
decision with a reason, not a default.

## The thesis: the reader is the hero, Nick is the guide

Nick asked "from a zoomed out perspective, how do these connect?" and answered it
himself — *"it's my life that's the connection."* That's right for the **reels**
and wrong for the **site**, and the difference is the whole design.

StoryBrand's central finding is that brands lose when they cast themselves as the
hero. The structure that works is: a character (the reader) has a problem, meets a
**guide** (who has walked it), gets a plan, and is called to act. On this site
Nick's life is not the subject — **it is the credential that qualifies him to
guide.** Hence the About section is titled "Who's writing these," is four short
paragraphs, and ends on *"You're the one doing the work here. I'm just the guy a
little further up the same road, yelling back about where the potholes are."*

The site's promise is Nick's own line, barely edited: **you don't have to pay what
I paid.** Headline "None of this is secret — it's just scattered" comes straight
from his "the information is already free, I'm just compiling it" framing. That is
the guide promise and it is honest, which is why it works.

## Navigation: visible, not a hamburger

Nick's first instinct was a hamburger. The research says no, and it isn't close.

NN/g, 179 participants across 6 sites, phone and desktop: hidden navigation cut
discoverability by **~20%**; visible nav was found and used **1.5× as often** on
mobile; desktop users missed hidden nav **almost 2× as often**; task completion was
**39% slower on desktop, 15% slower on mobile**.

Hamburgers are for hierarchies too deep to show. **Three sheets is not that.**
The 2026 pattern that holds up is 3–5 visible items plus overflow behind a tap —
never everything behind the tap.

**Revisit at sheet 8–10.** At one a week that is roughly October. The move then is
grouping (topic hubs), not hiding — keep the 3–5 strongest visible and let the
overflow collapse.

Nav links are `min-height:44px`. A nav link too small to hit forfeits the entire
argument for visible nav.

## The real gap was never a menu

Before this, every sheet ended with one link back to the index. **Every sheet was a
dead end.** Someone finished the AI sheet — the one promised on camera — and their
only move was backwards to a list.

Each sheet now ends in the sequence Nick specified: **value first, then the ask.**

    next sheet  →  sign up  →  DM / follow / share

`Read next` is a real recommendation, not a shuffle: 01 → 02 → 03 → 04 → 01. Find
the why, how wiring changes, what to do about it, then how to sort the ideas the
doing generates — and back to the why.

## The signup, and the promise it nearly broke

"No signup, no email — nothing here to collect" appeared **13 times across 4 pages**
and in live Instagram captions. Adding a form naively breaks Nick's word in public
on the exact trait he sells.

**The line that resolves it, and it makes the offer stronger:** the *sheets* ask
for nothing — no gate, no wall, no email to read a word. The list is the **only**
thing on the site that asks for anything, and it is opt-in. The contrast is now the
argument: everyone else gates the content and begs for the email; this site gives
the content away and mentions the list once.

Sheet copy changed from *"no signup"* to *"no gate"* and *"this sheet asks you for
nothing."* Still true, still checkable.

⚠️ **"You'll have a say in what I build next" is only true if Nick actually asks.**
If the list collects emails and never asks a question, it is a lie by the standard
this whole operation is held to. **The first email has to ask one.** That is a
commitment, not a flourish.

## The signup ships in two stages — `optin.py`

The account did not exist when the site shipped (both Buttondown endpoints 404'd,
checked, not assumed). A form POSTing to nothing gives every reader an error page,
on a site whose whole pitch is "no catch." So the slot ships **designed and honest**
and activates in one command:

```
python _tools/reels/optin.py --check     # is the account live yet?
python _tools/reels/optin.py --pending   # DM-first block, no form  (current)
python _tools/reels/optin.py --live      # real subscribe form
```

`--live` **refuses to run** while the endpoint is dead (override with `--force`, and
don't). It edits all four pages together so they can never disagree.

The pending copy says the true thing — *"the list isn't open yet, I'm still building
it, and I'd rather say that than put up a box that doesn't work"* — and routes to the
DM, which Nick's own content playbook calls the money step anyway. Admitting the seam
costs nothing here; it is on-brand for a site selling "no catch."

## Form endpoint

    https://buttondown.email/api/emails/embed-subscribe/nicksdadhax

Written against the handle Nick already owns everywhere, so it goes live the moment
the account exists — no code change. **If he registers a different username, that
string in `index.html` and in the three sheets is the only edit.**

Chose an email tool over a form-to-spreadsheet because *sending* is the promise —
"first to hear" is worthless if there is no way to send.

## The Toolbox (renamed from "The Tools", 2026-08-14)

Nick's call: the nav button IS a toolbox. Each nav chip carries a small inline
SVG toolbox whose lid pops open on hover/focus (`.tbx` in site.css — `.toolbox`
was already taken by the tool pages' tail link). On index, the `#tools` heading
has the same icon and the lid swings open when the section scrolls into view
(tiny IntersectionObserver at the bottom of index.html — no network, no storage,
the privacy copy stays true). That scroll-open is the mobile show, since phones
don't hover. The SVG carries `fill`/`stroke` presentation attributes so it
renders correctly standalone; outwit-the-devil.html doesn't link site.css and
carries its own copy of the icon CSS in its style block.

## Files

- `site.css` — shared chrome only (nav, tail, optin, CTA row). Every page keeps its
  own `<style>` and its own `:root` (dark-only: log.html's light-mode flip was removed
  10/05 after it turned the page white in previews and on light phones). Additive on
  purpose: one copy of the shared parts instead of four that drift.
- `index.html` — landing page **and** catalog. It is a homepage, correctly: multiple
  visitor intents. The single-CTA discipline applies to the optin block, not the page.
- `queue-b7f3a91c.html` — private reel queue board. noindex, never linked from index.

## The story spine (Nick's direction, 2026-08-10)

Every weekly tool ties to **the theme he's posting on that week** — the tool is a
chapter, not a random drop. Storytelling is the frame because that's how people
actually learn and attach: each tool page carries (1) a bit of the running story and
(2) a short first-person "why this one was useful for me" beat, told in story mode.
Tool 04 got its beat retroactively: the notes-app confession — years of a brain-dump
list, and the only year-over-year difference was *a longer list*.

Two mechanics every tool should end on, added to 04 and standard going forward:
- **The boulder question.** "Most problems aren't about what you know — who you
  know. Name one person you can call who'd push the boulder even the smallest way.
  Now make the call." The call is the universal next-best-action.
- **The AI prompt.** If the tool can't compute a personalized output itself, it
  hands the user a copyable, quality-framed prompt for whatever AI they already use
  — plus, where possible, a loop/automation to keep pursuing it.

## Tool 05 brief — Why Your Side Gig Wants an LLC

The story (Nick's, told once-upon-a-time style): a good boy followed the path his
folks and the generations before him prescribed, without question, and excelled at
nearly every stop on it. Then one day he's got his own family, gray hairs coming in,
and a sense of a life not yet lived nagging at him. A calling to take control of his
own path — no idea where to begin. So he took the next best step that inspired him
(prescribed, oddly, by yet another authority figure — but one he *chose*, because
they lived a version of the life he wanted). Without yet knowing what value he'd
give the world, he opened his first LLC.

Who it's for: the dad with the gnawing gut feeling and the weight on his shoulders
saying he's capable of more. The tool's job is to turn "someday" (i.e. never) into
this year, this month, this day.

The deliverable when someone finishes: (1) an LLC actually set up, and (2) a north
star / framework built on their *own* current skills and asymmetric advantage —
network, skills, whatever they already hold. If the page can't customize that
output, it hands them the AI prompt that will, plus a loop or automation to pursue
in relation to it. Boulder question + call at the end, per the spine.

⚠️ Honesty rails for 05: no legal or tax advice — plain-language "why a container
helps," and "ask your accountant/attorney" where it counts. Same no-gate promise.

## The relaunch — page-per-job architecture (Nick's call, 2026-08-15)

Nick: "there's legitimately just too much going on on the home page… each page
needs its own specialty and focus." And the refocused vision, his words distilled:
**the brand promise is "make the life of a Dad more POWERFUL," not easier.** Two
lanes: make the trivial easy (bag→bowl, claw-hammer carries the plywood — new
perspective on ordinary things buys back time) so you can spend it on the hard
work that matters — dad, husband, productive member of society, impact in your
direct community. The site is a framework toward a purpose-filled life.

The map (research-backed: StoryBrand section order, NN/g one-job-per-page,
single-CTA evidence — full report in agent transcripts 8/15):

- **index.html — orientation & story ONLY.** Hero (kept) → the turn
  (easier→powerful) → two lanes → guide block → 3-step plan → ONE CTA (the
  Toolbox door, lid animates) → "New this week" line → optin #next (optin.py
  still targets it — do not rename the anchor) → footer (view-source trust line,
  houses one-liner). Old #tools/#houses hashes JS-redirect to the new pages.
- **toolbox.html — pick a tool.** Owns the #tools identity, lid opens on
  arrival, cards newest-first, sealed 06 card. ⚠ TUESDAY FLIP now happens HERE
  (the sealed card moved off index — flip instructions in the toolbox.html
  comment still apply, plus remove outwit's gate block + robots meta).
- **houses.html — the seller offer, alone.** Full pitch moved verbatim from
  index. Nav keeps its "I have a house" chip (kept against strict research
  advice — it's the money channel; deliberate call).
- **log.html — proof of cadence.** Unchanged content, nav made consistent.
- Tool pages unchanged except nav/tail links → toolbox.html / houses.html.
  Their .buyhouses tail sections stay (8/9 audit: deep-link traffic never sees
  the homepage).

GitHub scan verdict (8/15): in-house workflow beats available skills; worth
adapting someday: anti-slop design checklist (jiji262/claude-design-skill),
axe-core pass bolted onto audit.js.

**Tail change, supersedes the 8/8 "DM / follow / share" trio:** the three-button
IG row at the bottom of every tool page is gone (critique loop 8/15: five
buttons to one URL was the only funnel-smelling spot on the site). The tail
sequence survives with less noise — next sheet → optin block (share ask + one
DM button). "Tell me in the comments" phrasing became "DM me" — no comments
exist on-site. Tool pages mark the Toolbox chip aria-current="true" (inside
the section), real pages use "page"; site.css matches bare [aria-current].

## The yellow grammar (Nick flagged "color scheme is off," 8/15 relaunch night)

Signal yellow #FFC629 has exactly three jobs, in this order, and the relaunch
briefly broke them by using yellow as a voice instead of a scalpel:
1. **SOLID yellow block = the one primary action on the page.** The gate button,
   the optin button, the Toolbox door. ONE per page, never two.
2. **Thin yellow = small mono labels and marks.** Section tags, sheet numbers,
   "open the tool," lane tags, plan numbers, one left-border.
3. **Yellow prose = at most one bold phrase per zone** (the thesis line, the
   optin ask). Never whole link-sentences, never bold link rows, never the
   footer as a yellow wall.
If a screen shows more than one loud yellow element, the hierarchy is broken —
strip until the primary action is unmistakable.

## Story-first is law (Nick, 2026-08-15)

Storytelling is the skeleton of everything this operation makes — the site, each
tool, every post. Humans move on story, not information. Every new artifact gets
a story pass before it ships: who's the hero (always the reader), what's the
negative force, what instrument do they leave with. The site-wide frame is the
hero's journey with the reader early in theirs; Nick is the guide, never the hero.

## Tool 06 — the Devil's character law + chapter frame (story pass 2026-08-15)

**The character law (Nick's rule):** the Devil names every concept by its NEGATIVE
form — he is the negative forces personified, so a virtue never appears in his
mouth under its positive name. Impatience, never eagerness. Drift, never rest.
Stubbornness, never persistence. The bribe, never comfort. Borrowed opinions,
never education. His flattery is bait; his endearments ("friend") are
condescension; his honesty arrives only when literally cornered, grudging or
tolled. He NEVER praises, encourages, coaches, or uses hero-language about the
player — a dare is the closest he comes. His one fear (definite purpose + a plan
in motion) is always framed as "a problem I have no tool for," never admiration.
Only THE TABLE (narrator, clinical mono) and the site-owner voice (story note,
attribution) may frame the player hero-positively.

**The chapter frame:** this tool is one early chapter of a hero's journey — the
first close look at the antagonist (vast, bored, certain, doesn't rate you yet)
combined with the first real fight, which is against a PHANTOM wearing his
costume, not the man himself. Winning it is real skill; the copy is the only
reason the fight is winnable tonight. The hero leaves with the enemy's whole
playbook and one instrument: the well-aimed open question. The win line is the
emotional spine — no praise from him, just distaste at what the player is
becoming, echoing the 7th confession's "now forget I said it." (Private
structural reference: young hero's first courtyard exchange + the phantom
duel — never named in page copy.)

## Tool 06 — clunk pass (drifter-persona audit, 2026-08-15)

Nick called the tool clunky and story-thin; a full journey audit (home page →
gate → game → closer, run in persona: a drifter on the verge of discovery,
10:40pm, phone) agreed. The fixes, and why they stay:

- **The gate is a hint ladder and a door, not a wall.** Misses hand over more of
  the answer; the third miss opens the door anyway with a sneer and brands the
  session a drifter (his opener changes). A lockout in front of the best content
  was the #1 reader-loss point. Body scroll locks while the door is shut.
- **Lines arrive on beats.** say() renders through a queue — the devil pauses
  ~750ms behind a "…" while he considers you; the table follows a half-step
  behind. Instant replies read as a vending machine, not a presence.
- **The devil's first line is personal.** He names the thing you keep "thinking
  over" before you ask anything — the one moment the fiction reaches through the
  glass, moved from a random mid-game bait to the opener.
- **Truth costs him.** Every confession pays +20s back (capped at 5:00), so
  reading his best paragraphs is never punished by his own clock.
- **Voice is muted by default** and even opted-in he only speaks lines ≤14 words
  — the browser robot reading an 80-word confession broke the fiction.
- **CRAFT % lives only in the debrief.** A live percentage is a rubric; he
  scores you, the table doesn't.
- **Preamble collapsed** to one "Before you sit" block (Start ~1.7 screens from
  top, was 2.4); the owner's origin note moved below the game, by the credit.
- **The closer is staged.** Only the open-question field shows until it's
  answered; then the decision + "text them tonight" (a 10:55pm dad can send a
  text; he cannot make a call).

## Gate

Every page audited at 375px with `_tools/web/audit.js` before it ships: **PASS,
zero warnings**, including tool 04 (2026-08-10) audited in its fully-expanded state.
Nothing ships without re-running it.

**Calibration note (2026-08-11, tool 05 ship):** the LONG/DENSE warnings now fire
on *every* tool page in fully-expanded state because the standard tail (~250 words)
plus the story beat grew the fixed overhead — re-measured, shipped tool 04 itself
reads 981 words / 5491px expanded. So the working gate is: **zero FAILs, zero
fixable warnings (squashed/overflow/tiny/contrast/tap/links), and density at or
near 04 parity.** Tool 05 shipped at 995 words / 5965px expanded — and ~60 of
those words are the audit's own test input + the generated north star. If a future
page beats 04's density meaningfully, tighten this note.

Tool 05 (side-gig-llc.html) shipped 2026-08-11: audit PASS, zero fails, density
at 04 parity. Chain is now 01→02→03→04→05→01. Index carries a titleless "06 — in
the shop" card (next week's tool comes from next week's story; no false promise).

## Publishing runs on GitHub Actions (2026-08-12)

`.github/workflows/publish.yml` fires `publisher/publish.py` at 14:00 / 18:00 /
23:00 UTC — 9am / 1pm / 6pm Central while CDT is in effect. It takes the next
eligible item out of `queue.json`, posts it to Instagram and the Facebook page,
marks it posted, prunes the mp4, and commits the queue back.

**Why it moved:** it used to be a Windows Scheduled Task on Nick's laptop. A
laptop that is asleep can be woken; a laptop that is off cannot. That produced a
zero-post day on 8/7 and two missed slots on 8/12.

**Required repo secrets** (Settings -> Secrets and variables -> Actions):
`IG_USER_ID`, `META_ACCESS_TOKEN`, `META_PAGE_TOKEN`. Values live only in
`Rook/_local-secrets/meta-ig.env` on Nick's machine — never in this repo.

**Never add a `pull_request_target` trigger.** This repo is public. Secrets are
withheld from fork pull requests, which is what keeps schedule + manual dispatch
safe; `pull_request_target` would hand them to arbitrary PR code.

`queue.json` here is the single source of truth. The reel loop pulls, appends
new cuts, and pushes. Both publishers commit their result so neither re-posts
what the other already put out.

## Tool 06 went public (2026-08-18)

`outwit-the-devil.html` — the interrogation game — lost its field-test gate on
schedule (scheduled flip, Nick in the Boundary Waters): riddle door, three-try
lock, and `noindex` all removed; nav meta now "free · no gate". The toolbox's
sealed devil card became a normal open card and an 07 "in the shop" placeholder
took its slot. Read-next chain now runs 05 -> 06 -> 02 (the rhythm confession
hands off to neuroplasticity on purpose — same machinery, pointed the other way).
The unused `a.card.devil` styles stay in toolbox.html for the next sealed-door
pre-launch — the teaser pattern is worth repeating.

## Tool 09 — The Cabinet Run (built 2026-09-05 as 08, renumbered 09 on 2026-09-14; the flip is Nick's)

`cabinet-run.html`. Born the same day out of the mudroom build: a 93 3/4" wall, a
9-ft ceiling, an AI chat that invented a "window nook" off two numbers on a sketch,
and a rendering that looked finished. The tape closed it — 1 7/8 + 30 + 30 + 30 +
1 7/8 = 93 3/4, 90 + 18 = 108 — and then the house brand turned out not to make
that pantry in 30 wide. The tool does the part that saved the project: wall +
ceiling (+ optional window) in, every stock-width composition that closes within
3" of slack out, ranked (uniform widths first, then symmetric, fewest boxes, least
slack), plus tall+upper stacks that land within 4" of the ceiling, the window
flagged into its bay, and the search strings for the desk. Two rails: the 24-inch
trap, and "confirm the tall width exists FIRST." Same privacy contract
(sessionStorage, no network). Story beat is first-person, honest; closers are the
boulder question and an AI-review prompt that forbids invented products/prices.

Engine notes: compositions are ordered (so 24+36+30 and 30+36+24 both appear —
that's intentional, a window can sit in either); a pick that turns "bad" after the
window is entered re-picks the top row; `frac()` renders sixteenths. One real bug
shipped and was caught in the audit pass: a self-referencing gcd closure that threw
on any non-integer — if the page ever shows 0 runs for a sane wall, look there.

Gate (2026-09-05, 375px, fully expanded with the mudroom numbers): **PASS, zero
fails**, 1080 words / 6067px expanded — 05 parity (995 / 5965). Lists capped at 3
rows each to get there; the first draft was 1795 / 8195 and failed TOO LONG.

Chain: 07 → **08** → 04 (the rendering was Fantasy until the tape made it
Testable). Toolbox card 08 live, 09 "in the shop"; index "New this week" points at
08; 07's titleblock reads 07 of 08. Branch `tool-08-cabinet-run`, not pushed —
Nick merges/pushes Tuesday after his own look.

**Renumbered to Tool 09 (2026-09-14).** The Decision Forcer shipped as 08 on 9/08
while this sat on its local branch. Rebased onto main as `tool-09-cabinet-run`:
chain is now 07 → 08 Decision Forcer → **09 Cabinet Run** → 04 (08's tail used to
loop to 02). Toolbox card 09 live, 10 "in the shop", index reads "Nine free tools"
and "New this week" points at 09, and the titleblocks read 07/08/09 of 09. The
branch-only notes above are kept as history.

## The four-beat open (Nick's direction, 2026-09-19) — and the check that enforces it

Nick, looking at Tool 09: *"you don't have a very good intro that describes what the
tool is doing for a person, and why it's useful... it's pointless to create tools that
nobody uses, and nobody will use a tool if they don't understand what it's for."*

He was right, and the uncomfortable part is that **the doctrine for this was already
on this page.** "The reader is the hero, Nick is the guide" has been the thesis since
August: *a character has a problem, meets a guide, gets a plan, and is called to act.*
Tool 09 shipped opening with an aphorism, then a definition of the mechanism, then
Nick's own story — the reader's problem never stated, and Nick's life promoted from
**credential** to **subject**, which is the exact inversion the thesis warns about.

So this is not new doctrine. It is the old doctrine given an **order** and a **meter**.

### The order — all four, before the first input

1. **PROBLEM** — their situation, in their words. A pain they already have, not one
   the page has to teach them to feel first.
2. **PRICE** — what it costs to keep guessing. Stakes, and why now.
3. **PROMISE** — the artifact they walk out holding. A thing, never an adjective.
4. **PROOF** — it working on real numbers, *before* anything is asked of them. The
   council's own Value Architect lens already demanded this: *does the page look like
   it works in the first five seconds? Bought with proof and a visible mechanism,
   never with adjectives.*

Then the two rules that were already standard: the first input costs under ten
seconds, and the answer leaves the page (the boulder question, the AI prompt, a
copyable output).

**The mechanism definition is beat five, not beat one.** "Stock cabinets come in a
handful of widths. A wall comes in one" is a good line. It just cannot be the first
thing a stranger reads, because it explains a thing they have not yet agreed to care
about.

### The meter — `_tools/web/intro_audit.py`

```
python3 _tools/web/intro_audit.py --live        # all live tools
python3 _tools/web/intro_audit.py page.html
python3 _tools/web/intro_audit.py --selftest
```

It measures the mechanical shadow of the four beats: how much framing exists before
the first input, whether the opening addresses a reader at all, second-person density
across the intro, and whether a concrete number appears before the ask. It cannot
judge whether the problem named is the *right* one — that judgment stays with the
Sunday routine, exactly as `council.py` leaves scoring to Claude.

**First run, 2026-09-19, ranked by second-person density:**

| Page | density | note |
|---|---|---|
| 7-layers-of-why | 0.092 | the benchmark |
| outwit-the-devil | 0.061 | |
| start-with-ai | 0.053 | but 972 words before the tool — a wall |
| side-gig-llc | 0.050 | |
| decision-forcer | 0.049 | no proof number |
| stop-block | 0.043 | no proof number |
| fact-testable-fantasy | 0.036 | |
| neuroplasticity | 0.033 | 550 words — a wall |
| **cabinet-run** | **0.023** | **worst on the site**, and its only "you"s were in the privacy notice |

Tool 09 was measurably the least reader-addressed page of the nine — a quarter of Tool
01's rate. Nick caught that by eye. After the rewrite: **0.038, clean pass.**

### The check was wrong first, and got tuned — not skipped

Its first version counted the nav as opening copy, so every page "opened" with
*@nicksdadhax Tool 09 free no gate Home The Toolbox The Log* — twenty words of
furniture that masked the exact defect it was built to find. It scored Tool 09 a PASS.
Chrome is now stripped before anything is measured.

Same rule `audit.js` and `aeo_audit.py` both live under: **when a check misses the real
one, fix the check and write down why.** Skipping its output is what is not allowed.

### Still owed on the older pages

`start-with-ai` (972 words) and `neuroplasticity` (550) bury their tools under walls of
intro. Tools 06, 07 and 08 carry no concrete number before the ask. None of these are
FAILs; all of them are the retrofit queue.

## Tool 10 — The Cleat Wall (built 2026-09-22 by `dadhax-weekly-tool`, ships Tue 9/29)

`cleat-wall.html`. Council pick 9/22 (83.9; runner-up Past Fine 75.9, banked). The
implementation layer of `ARC-2026-09-20` ("the wall does the storing", easter egg **45**).
Wall width in (everything else defaults: rails 16→80 every 8, studs 16 o.c., first stud
at 16, 4" strips); out comes rails + heights, 45° rips, sheets, stud marks, screws, rail
pieces split so **every joint lands on a stud**, and hanger/stop counts. Engine is a
pure `plan()` function; pieces pack first-fit-decreasing into 96" strips with a 1/8"
kerf. The dek's proof line (10-ft wall → 9 rails, 12 rips, 2 sheets, 144 screws) was
computed by that engine; if the engine changes, re-run it and fix the sentence.

Story beat is Nick's own words only: `ig-0908-cleat101` caption (90% of the garage, no
shed), `ig-0912-cleathub` (office nook three years ago → backpack hub), `ig-yt-stop`
(hangers fell off until the stop), cleat long-form yt:y9Z-vIpuY38 ("rip a 45 … whole
garage in a weekend"), and his Gemini chat "Plywood Tool Holder Demo" (the AI drew the
cleat backwards and forgot the mirroring piece). Rails: screws into studs only, "this page
doesn't know your wall." Boulder question carries last week's "third thing".

**Launch reel (S7 path 1):** repost `ig-0908-cleat101.mp4` "This is why I don't need a
shed" (source_raw `20260907_120012.mp4`) under a catalog prefix, caption rewritten so the
45 pays off and the one link is `https://step427.github.io/dadhax-reels/cleat-wall.html`.

**Rip math corrected 2026-09-30 (hotfix; Nick caught it off his own saw setup).** The 9/22
engine split every strip "down the middle" into one wall half + one hanger half, gave no
fence number, and defaulted to a 4" strip (~2 5/16" cleats, not the 3" Nick builds and
films). Now: the input is **finished cleat height** (default 3, id `height`, replaces
`strip`); fence = height − 3/4; strip = 2·fence + 3/4 + 3/16 (a 1/8 kerf at 45° eats 3/16
across the face) → **5 7/16 strip, fence 2 1/4**; one pass makes **two wall cleats**, so
strips = half the 96" cleat lengths. Hangers are their own stock: 1 3/4" cleats from a
2 15/16 strip (fence 1), 5" plates, 3/4" stops, 8" per hanger, all counted in the sheets.
Rail heights now print as **bottom edge**. Gap warning fires under height + 2. The proof
line above is now **9 rails, 6 rips, 1 sheet, 144 screws** (2 sheets with 30 hangers); the
9/29 launch caption and its `log.html` copy still say "twelve rips, 2 sheets" and are left
as the record of what was posted. Engine checked against Rook `captures/_tools/cleat_cutlist.py`.
`silva` review 9/30: FIX, applied (saw-safety line `oSaw`, orientation sentence in the dek,
cleat height clamped 1.75 to 3.25 because the 5" plate's stop lands on a taller rail, spacing
warning under max(height + 2, 6), "construction screws, not drywall"). Left for Nick: screw
gauge and plywood grade (silva wants cabinet-grade named). Not done here (next Sunday build): the "behind a workbench?" 6"/12" toggle and the spacer line.

**Zones + videos (2026-09-30, Nick: "pre-fill the numbers recommended by my experience ... the PT background should be highlighted").** One switch, "Is this wall behind a workbench?": Yes = rails every 6 from 40 to 88 (the default, and the dek's proof line: 9 rails, 6 rips, 1 sheet for the rails, 144 screws); No = every 12 from 16 to 88. The switch clears typed rail numbers so it visibly wins. Spacing is Nick's; the 40 and 16 start heights are placeholders until he gives his own. A fourth why-item carries the PT reasoning in his words (wellness lane: his wall, his reasoning, no clinical claim). A second story panel LINKS the wall tour (yt:y9Z-vIpuY38), `ig-diy-cleatwall` and `ig-0912-cleathub` on Instagram and Facebook (`facebook.com/reel/<fb_page_video_id>`). Links only, never embeds: the page promises no outside calls. The "One 45, two cleats" why-item was cut to stay under the TOO LONG line (now 8.3 screens; the next addition has to remove something).

**Output is numbered steps with a picture each (2026-09-30, Nick: "add a little image of the cuts at the associated step ... bullets and steps help us humans stay on task").** The cut list is seven `.step` blocks (Buy, Rip the strips, Cut the 45, Cut the rails, Mark the studs, Screw on the rails, Build the hangers), each a 72px inline SVG + mono heading + short bullets; saw warnings are `li.w` with a red "!" marker. Built in `refresh()` from one `steps` array that "Copy the cut list" also reads, so the two cannot drift. Steps are `div`s, not `ol > li`: the audit counts an outer `li`'s words and FAILed it as a wall (83), and a picture beside the bullets SQUASHED them to 175px, so the picture sits in the heading row. The orientation paragraph in the dek was cut; step 6's picture carries it. 8.4 screens.

**Paired strips (2026-09-30, Nick's idea).** One strip now yields a wall cleat on the fence side and a hanger cleat as the offcut: width = wall cleat's short face + 45° kerf + hanger cleat's wide face = 2 1/4 + 3/16 + 1 3/4 = **4 3/16** (Nick's first sum, 4 15/16, added both wide faces and counted the 3/4 bevel run twice). `pairStrips = min(hanger lengths, wall cleat lengths)`; leftover wall cleats come two-per 5 7/16 strip; the 2 15/16 / fence 1 strip survives only when hangers outnumber rails. The fence stays at 2 1/4 for every bevel cut. 10-ft bench wall + 30 hangers: 3 at 4 3/16 + 5 at 5 7/16, still 2 sheets, 13 wall cleats (1 spare) + 3 hanger cleats. `silva` 9/30: FIX, applied (scrap test measures the OFFCUT and corrects the strip width, never the fence; "leave the offcut until the blade stops"; the nerves line sits after the hard checks, not instead of them). Silva rates the safety gain as modest (more push-shoe room, one setting) and found no named source for "wider piece against the fence", so the page does not print that as a rule. Assumes true 3/4 stock and a 1/8 blade. 8.5 screens: at the limit.

**Rail profile is Nick's three zones (2026-09-30, second correction).** Inputs are now lowest rail (18, his), bench top (36, a placeholder he has not confirmed) and ceiling (96); "Highest rail" and "Rail spacing" are gone. Rails step 12 below the bench and above 108, 6 from the bench to 108; the top rail's bottom edge stops at ceiling − 3 − 1. "No workbench" = 12 all the way. 10-ft wall, 8-ft ceiling: 11 rails (18, 30, 42 … 90), 8 rips, 1 sheet, 176 screws = the dek's proof line. Spacer blocks print as gap − 3 (3 or 9); "start at the bottom, work up" and the glue + brad-nail line are his pro tips. Cut the "Studs, not drywall" why-item to stay under TOO LONG (the steps and the red note carry it). 8.5 screens.

**Audit fills (Tool 10):** `--fill wall=120 bottom=18 bench=36 ceiling=96 oc=16 first=16 height=3 hang=30 callName=Sam` — every input the page needs set before its real output exists on screen. Never a real person's name or a sensitive number.
→ PASS, 984 words / 5636px expanded (09 is 1170 / 6557). The `.redline-note` background
is the solid composite `#20130E` instead of `rgba(232,80,44,.08)` because the audit
reads the translucent one as 1:1 contrast; same look. `decision-forcer.html` still
carries that pre-existing CONTRAST warn (not touched beyond its titleblock).

Chain: 09 → **10** → 04. Toolbox card 10 live, 11 "in the shop", index "Ten free tools"
+ "New this week" → 10, titleblocks 07/08/09/10 read "of 10" (01–05 still read "of 05",
as they did at the 09 ship).

## The Log's headliner video (2026-10-05, Nick's call)

Nick: *"why aren't we having this be the headliner video? It summarizes pretty much
the whole journey pretty quick."* The reel is "too far gone" (IG `Dbl-A5EBSXa`,
posted 8/3, the reel loop's `out-flipdone-v5`). It now sits under the "One old house"
h1 in `log.html`, ahead of the eight-part arc: the short version first, the long one
below for whoever wants it.

- **Self-hosted, not embedded.** Instagram's `/embed` is dead (8/9), and a native
  `<video preload="none">` makes no outside call until the reader taps play, so the
  site's "nothing here watches you read it" promise holds. `one-old-house.mp4`
  (H.264 720x1280, faststart, ~9MB) + `one-old-house.jpg` poster sit at the root.
  **Never add `one-old-house.mp4` to `queue.json`.** The publisher's prune deletes
  any file whose queue rows are all `posted`.
- **This is the clean cut, not the IG upload.** The live IG version still carries
  the street address three ways: spoken + burned-in karaoke at 0:00-2.6, the porch
  number plate through ~4.7s, and the number beside the red door in the closing
  shot. This was flagged 8/4 and never reposted. The house has an occupant. The web cut
  starts at 3.55s on "Get this flip done", blurs the strip above the hook bar
  through the porch shot (the hook bar is punched back in sharp), and runs a tracked
  blur on the door number from 39.44s on. Gated on the render at full res, every
  frame of both windows, plus a Whisper transcript (the address is spoken only at
  0.00-2.56).
- **log.html is generated.** `Rook/_tools/reels/build_log.py` rewrites it 3x a day,
  so the same block has to live in the builder or the next rebuild wipes it. The
  patch is in Rook `captures/` (2026-10-05).

## The Flip — One Old House story page (live 2026-10-05)

The nav label "The Log" became **"The Flip"** on 14 pages; the URL stays `log.html`.
`build_log.py` now carries the story: `STORY_LIVE = True` (the 3x-daily rebuild
regenerates it), `--draft DIR` renders a preview that never pushes, and chapter clips
are `file:NAME.mp4|label` entries that play on click and render only if the mp4 sits
beside the page. All four chapter clips + the headliner are self-hosted (YouTube
embeds can't load inside a claude.ai artifact preview, and they make an outside call).
Every clip passed the address gate on the render (frames, audio, captions). Nothing
from the contractor dispute goes on this page. Already-published videos stay up (Nick,
10/05); the gate applies to new cuts. Clip recipe: Rook CAPABILITY-INDEX, site-clip row.

## Robo Run — bonus page, not a numbered tool (staged 2026-10-16, ships Tue 10/20)

`robo-run.html` plus one line on `toolbox.html` (below the collector note, clear of the weekly card
flip). A three-level game: a side-scrolling run, top-down soccer against a dust-bunny team, and a
behind-the-kart race drawn with our own Mode-7-style renderer (no code, ROM or art from any
commercial game, by design). Nuts are the pickups; five hidden bolts per level, a star for all five.
It is NOT in the Tool NN sequence: no number, no titleblock "of NN", no read-next chain change, and
the weekly routine's toolbox count and watchdog ignore it.

Story is Nick's: built on a tangent while mocking up his basement remodel with an AI; the page links
his Instagram and YouTube profiles for the build. The private 3D model is never linked. Closer is a
copyable "build one with your kid" prompt (tested on a small model: its game ran first try).
Privacy contract holds: no network calls after load, no storage.

Audit fills: none (no inputs). `intro_audit.py` warns "words before the first input" only because the
page has no input; the game sits ~60 words down. Ship: a one-time routine (`robo-run-tuesday-ship`)
merges `robo-run` after the Tuesday tool ship, re-auditing `toolbox.html` against that morning's main.

## Tool 11 — The Sheet Plan (built 2026-10-04 by `dadhax-weekly-tool`, ships Tue 10/6)

`sheet-cut-plan.html`. Council pick 10/02 (71.1; runner-up Past Fine 67.2, banked), re-scoped
to a one-day build. The implementation layer of `ARC-2026-10-04` ("the second trip to the
store", easter egg **an eighth**). Parts list in (one per line or `;`-separated: qty, length x
width, optional name; fractions like `34 1/2` parse; the longer side is taken as length, with
the 8-ft grain), sheet size and kerf default to 96 x 48 and 1/8. Engine is rip-first: group
parts by width, first-fit-decreasing each width's lengths into full-length strips (kerf between
pieces), then FFD the strip widths across sheets. A near-miss pass trims one width by up to
1/2" and reports it only if that saves a whole sheet. Output is four `.step` blocks (Buy, Rip,
Crosscut, Mark) built the same way as Tool 10's. The textarea is prefilled with the example on
first load so output exists before a keystroke (the Value Architect's design-against).

The dek's proof line (shelf unit, 72 tall x 16 deep, five shelves + a kick → 3 sheets; 15 7/8
deep → 2) was computed by the engine; if the engine changes, re-run it and fix the sentence.
The red rail is "this page doesn't nest parts" and names cutlistoptimizer.com, the free tool
Nick's own reels recommend (give-first means pointing at the better tool).

Story beat is Nick's own words only: `ig-diy-cutlist` ("I wasted a lot of plywood learning this
the other way. The free tool is better at it than I am"), `ig-yt-cutplan` (pencil and grid
paper, the stock you already have, then the cut list), `ig-0908-waste` ("every board you don't
waste is one you don't buy"), `ig-yt-sheet` (break a sheet down on the floor; "a good third
thing"). Links only, never embeds.

**Launch reel (S7 path 1):** re-cut posted `ig-yt-cutplan.mp4` "Plan the cuts before you buy
wood" (source_raw `yt:c7Wh-xcTYhA`) under a catalog prefix, the way cleatwall re-cut cleat101,
with the shelf-unit numbers in the caption and the one link
`https://step427.github.io/dadhax-reels/sheet-cut-plan.html`. This is the council's test of
the deep link on a non-cleat theme (falsifier in `BRIEF-2026-10-02.md`).

**Audit fills (Tool 11):** `--fill "parts=2 sides 72 x 16; 5 shelves 34 1/2 x 16; 1 kick 34 1/2 x 3 1/2" sheetL=96 sheetW=48 kerf=0.125 callName=Sam` — every input the page needs set before its real output exists on screen. Never a real person's name or a sensitive number.
→ PASS WITH WARNINGS (LONG/DENSE only), 1013 words / 5781px expanded, Tool 10 parity
(984 / 5636). `intro_audit.py` PASS, 381 words before the ask, you-density 0.047.

Chain: 10 → **11** → 04. Toolbox card 11 live, 12 "in the shop", index "Eleven free tools" +
"New this week" → 11, titleblocks 07–11 read "of 11" (01–06 unchanged, as at the 10 ship).

## Tool 11 v1.1 — cut drawings + three-stage engine (built 2026-10-06, cloud session; NOT shipped)

Nick, 10/5: *"pictures are worth a thousand words... this is cut number one, two, three... in
this order because this is how we get the most out of the sheet."* Two changes, same page:

- **A drawing per sheet**, to scale, every cut a dashed line with a numbered badge. Under it is the
  numbered cut list in the same order: all the first-direction cuts, then crosscuts, then the
  small rips and trims. "At" is always measured from the fresh edge. The old text-only
  "Rip the strips" / "Crosscut the strips" steps are gone; Buy and Mark stay.
- **The engine** is three-stage: rip, crosscut, rip again. A narrow part can ride beside a wider
  one, the search tries both first-cut directions, and it keeps the fewest sheets, then the fewest
  cuts. 300 random lists: an extra sheet on 11, vs 95 for v1. Never worse than v1. 8/8 on the named
  projects, and the mudroom bench is 1 sheet. Harness: Rook `captures/_tools/sheet-plan-check/`.
- Copy changed in three places to stop describing the old engine: the "Rip first" rule box, the
  red note, and the copy/prompt assumption lines. The dek's proof line (3 sheets / 2 at 15 7/8)
  still holds and was re-checked.

**Audit (same fills as v1):** `intro_audit.py` PASS (382 words before the ask).
`audit_headless.py` PASS WITH WARNINGS (LONG/DENSE/line length only), 1120 words / 6531px.
The cut list is the added length. Record: `audits/sheet-cut-plan-a83a997a8696.json` (re-audited 10/6 after merging the shipped v1 and its nav rename, The Log -> The Flip).
**The Rook-side copy of that record is not in `Rook/_tools/web/audits/`** (cloud sessions write
only `captures/` there). The laptop must re-run `audit_headless.py` or copy the record from
here before `ship_gate.py` will pass it.

## 10/6 06:00: the queue-board prune wiped the story videos (fixed upstream)

`queue_board.py`'s `prune_posted()` deleted **every root `.mp4` not pending in the
queue**. The story page's five self-hosted clips (`one-old-house*.mp4`) aren't queue
items at all, so the 06:00 run pruned them along with held `ig-1005-drawer.mp4`.
Each was archived in `archive-posted/` on the laptop. `build_log.py`, finding no
files, then dropped every video from the live page. The fix is in
`Rook/captures/2026-10-06-queue_board-prune-fix.patch`: prune only files whose queue
rows are **all** `posted`, the same rule as `publisher/publish.py`. Anything not in
the queue is a site asset and is never touched. **Rule for any future self-hosted
page video:** it's safe at the repo root only because it never appears in
`queue.json`.


## Tool 12 — The Last Coat (built 2026-10-11 by `dadhax-weekly-tool`, ships Tue 10/13)

`last-coat.html`. Council pick 10/11 (82.0; runner-up Past Fine 67.2, banked; brief
`_tools/council/briefs/BRIEF-2026-10-11.md`; the gate still read DISTRIBUTION and the routine's rule
built the winner anyway because nothing built-unshipped existed). The implementation layer of
`ARC-2026-10-11` ("the last coat", easter egg **220**). Inputs: finish (oil poly / water poly /
wipe-on / shellac / paint, each setting typical can-label numbers), coats per side, recoat window
in hours (the can's number wins), top only vs every side bottom first, warm vs cold/humid (x1.5),
in-use date + hour. Engine `latest()` counts back from the need time: coats land 7a–10p only
(`snap`), bottom coats → flip wait → top coats → light use → hard; if coat one is already past,
the verdict offers fewer coats a side or the date the full plan gives, never a shorter window.
Output is numbered steps with a picture each (Gather, Prep, one per coat with its clock time, Flip,
Set a basket on it, Hard) plus an assumptions line. The dek's proof line (oil poly, three coats a
side, both sides, needed Saturday 5p → coat one Wednesday 4p) was computed by that engine and
checked in the preview on 10/11; if the engine or the FINISH table changes, re-run it and fix the
sentence. Red rail: "this page doesn't know your can."

Story beat is Nick's own words only: the `ig-yt-coats` caption (six coats, 220 between every one,
underside first, "finishing is where a good build gets ruined", "sanding between coats is the whole
trick"), raw `PXL_20261010_190334188` ("butcher block, you get a poly every side … bottom first …
the drips drip downward"), raw `PXL_20261010_205127175` ("dry enough, a little tacky"; "what are we
learning here? putting the actual tub in the fridge messes with the consistency; the roller is
probably okay"), and his Gemini chat "Butcher Block Polyurethane Application Guide" (10/10: the AI
said chill the wrapped BRUSH; he chilled the tub). "Company coming" stands in for the family detail;
the family stays out. Links only, never embeds.

`silva` 10/11: FIX, all seven applied (rag self-heating line hardened to "can catch fire … one
layer till stiff, or a bucket of water"; a 50–90°F floor on the cold toggle; paint = primer plus two
coats, counted; no solvent-wet roller in a food fridge, water-based only; shave flip drips with a
blade before the 220; "both faces take on moisture alike" instead of "can't cup"; the assumptions
line prints the multiplied flip/use hours; "stir it, never shake it"). Silva checked the typical
label numbers per finish as defensible when printed as assumptions with the can winning.

**Launch reel (S7 path 1):** STORY re-cut of posted `ig-yt-coats.mp4` "Three answers before
shellac, then 220 grit between coats" (source_raw `yt:QMJwTDorok4`; 0 likes / 167 views; the mp4 is
pruned from the checkout, recover it from git history) under a catalog prefix, the numbers in the
caption (three coats a side, Saturday at five → Wednesday at four) and the one link
`https://step427.github.io/dadhax-reels/last-coat.html`. Path 3 fallback: a sub-20s cut of
`PXL_20261010_205127175` 8:18–8:40 + `190334188` 0:04–0:37 (the family exchange 7:05–8:01 is cut).
Tool 11's launch reel never reached the queue (BUILD-QUEUE #70): this one goes in the same push as
the merge, and the Tuesday journal line names the queue row.

**Audit fills (Tool 12):** `--fill coats=3 window=6 need=+5d needHour=17 callName=Sam` — every input the page needs set before its real output exists on screen. Never a real person's name or a sensitive number. A past `need` date renders the overdue branch and audits 7046px FAIL (10/20); `+5d` resolves to today+5 so it never rots.
→ PASS WITH WARNINGS (LONG/DENSE only), 1235 words / 6910px expanded, 8.5 screens, Tool 10 parity
(1245 / 6894 today). First audit was 1450 / 7688, a TOO LONG FAIL; trimmed by folding the
repeat-coat bullets into one "same for every coat after it" line, cutting the second why-item and the
"See it in the shop" panel (its links moved into the story paragraph). `intro_audit.py` PASS, 342
words before the ask, you-density 0.041. The finish/sides/shop buttons are not fillable (buttons,
not inputs); their defaults (oil, every side, warm) are the proof-line case, so the audit expands
the real output.

Chain: 11 → **12** → 04. Toolbox card 12 live, 13 "in the shop", index "Twelve free tools" +
"New this week" → 12, titleblocks 07–12 read "of 12" (01–06 unchanged, as at the 11 ship).
`log.html` untouched (generated by `build_log.py`).

## Tool 13 — The Fit Check (built 2026-10-18 by `dadhax-weekly-tool`, ships Tue 10/20)

`fit-check.html`. Council pick 10/18 (82.3; runner-up Measure Three Times 68.7, banked; brief
`_tools/council/briefs/BRIEF-2026-10-18.md`; gate still DISTRIBUTION, nothing built-unshipped, so the
routine built the winner). The implementation layer of `ARC-2026-10-18` ("draw it before you frame
it", easter egg **15**: inches from toilet center to the side wall). Inputs (inches unless noted):
toilet center to side wall + clear in front; shower width, length, clear in front of the opening;
bedroom width and length (ft); egress clear width, clear height, floor to the bottom of the opening;
finished ceiling, under the lowest beam/duct; hall width. Engine `check()` marks 14 lines against
common 2021 IRC minimums (R304 70 sq ft / 7 ft, R305 7 ft / 6 ft 4 under beams in a basement, R307 +
P2705 15 in side / 21 in front, P2708 30 in / 900 sq in, 24 in in front of a shower, R310 5.7 sq ft /
20 w / 24 h / 44 in, R311.6 36 in hall), prints the margin or the shortfall plus a one-line fix, and
writes the building-department questions (a short line becomes question one). Blank or junk input
falls back to the placeholder example, so output is on screen before a keystroke. The example has
one SHORT line on purpose (a 28 x 24 window = 672 sq in, under both 5.7 and the 5.0 below-grade
exception some codes allow): the lesson "20 by 24 meets both side minimums and fails either one". Red rail: "this page isn't your inspector". Sink rows were
cut for length (first audit 7736px FAIL); 15 in / 21 in also apply to a sink, add back only if
something else goes.

Sources, numbers verified 10/18 against ICC/IPC text quotes and county egress handouts (secondary
for R304/R305; the page prints the edition and "your building department wins"). Story beat is
Nick's own words only: raws `PXL_20261016_171613288` (laser walk; 591 → 583 → 587 → 584⅝ averaged),
`174712269` ("I don't know what's standard here"), `185757458` ("three feet, what's a normal
shower?"); the dek's "15½ inches from the shower glass. That clears 15 by half an inch" is the toilet-to-glass
side clearance on his plan (Build-Packs\Basement\_PICKUP.md, Silva fix 10/17). FIXED 10/19 (Sam): the dek used to
compare his 19¾ to the 15 rule, but 19¾ (`192240906`) is drain to the wall BEHIND the toilet, the rough-in
(13-3/4 to 15-1/4 depending on the foam, so the toilet is bought after the wall is decided), not the side clearance. Never compare 19¾ to 15. Links only (posted `ig-1016-basement-drawers`). The HVAC-room lesson traces to a
family member and is not on the page. No address, no family.

**Launch reel (S7 path 3):** sub-20s cut of `PXL_20261016_174712269` (0:54 radon vent "captured inside
the wall of the shower" → 1:47 "I don't know what's standard here") + `185757458` 4:35 "three feet,
what's a normal shower?", caption carries the 15½ / 15 numbers (side clearance; never 19¾, which is the rough-in) and the one link
`https://step427.github.io/dadhax-reels/fit-check.html`. Path 1 fallback if the cut stalls at Sam:
STORY re-cut of posted `ig-1016-basement-drawers.mp4` with the deep link. Queue it in the same push as
the merge.

**Audit fills (Tool 13):** `--fill tSide=15.5 tFront=24 shW=36 shD=48 shFront=30 bedW=12 bedL=17 egW=28 egH=24 egSill=40 ceil=90 beam=80 hall=42 callName=Sam` — every input the page needs set before its real output exists on screen. Never a real person's name or a sensitive number.
→ PASS WITH WARNINGS (LONG/DENSE only), 1132 words / 6974px, 8.6 screens, Tool 12 parity (1228 /
6887). `intro_audit.py` PASS after the dek was rewritten to "your" (first pass opened without
addressing the reader).

`silva` 10/18: FIX, all applied: the concrete-wall trap (finished face comes in 4 to 6 in; partdek +
dek), "call it an office" replaced (70 sq ft applies to any habitable room), the sill fix now says
cutting the foundation is permit/engineer work and a platform is the town's call, turning the toilet
keeps the 12 in rough-in, window fixes name the casement vs slider, the 5.0 below-grade exception is
named, and the red rail lists what is NOT checked (smoke/CO alarms, the well and its ladder, a
walled-in furnace or water heater, electrical and gas). Hall moved beside the sill input for length.

Chain: 12 → **13** → 04. Toolbox card 13 live, 14 "in the shop", index "Thirteen free tools" +
"New this week" → 13, titleblocks 07–13 read "of 13". `log.html` untouched (generated by
`build_log.py`). Robo Run's one-time merge task (Tue 10/20 11:30a) also touches toolbox +
SITE-NOTES; it rebases after this ship.

## Tool 14 — The Equal Split (built + shipped 2026-10-27 by `dadhax-weekly-tool`, Tuesday BUILD+SHIP)

`equal-split.html`. Council pick 10/27 (89.4; runner-up Past Fine 67.2, banked; brief
`_tools/council/briefs/BRIEF-2026-10-27.md`; gate still DISTRIBUTION, nothing built-unshipped, so the
routine built the winner). The Sun 10/25 build was BLOCKED by repo_guard (#99), so Tuesday built and
shipped in one run. The implementation layer of `ARC-2026-10-25` ("equal parts, no math", easter egg
**5-3/8**: the fence setting). Inputs: board width, pieces, blade kerf, bad edge to trim first. Engine
`split()`: n pieces = n−1 rips at one fence setting; piece = (width − trim − trim kerf − (n−1)·kerf) / n;
fence rounded DOWN to the sixteenth ("I'd rather go short"), the last piece is what's left (flagged
"runs wide; trim it by" when ≥1/32). Tape tilt = the smallest whole multiple of n past the width, marks
at each step. The "cut on the lines" line shows the negative force: ends lose half a kerf, middles a
full one. Proof line: 16-3/8, three, 1/8 → (16.375 − 0.25) / 3 = 5-3/8 exactly, which is the number Nick
set by feel; if the engine changes, re-run it and fix the dek. Red rail: "this page doesn't know your saw".

Story beat is Nick's own words only: posted `ig-1019-thirds` (raw `PXL_20261019_164919710`: "I'm not
very good at math", "a number that's easily divisible by three", tilt to 18, marks 6 and 12, "I'd rather
go short", fence 5-3/8) and raw `PXL_20261019_170651420` ("three equal shelves", "right on the money").
Never "zero waste" (capture fact-check). Links only, never embeds. No family, no address.

`silva` 10/27: FIX, all five applied: the rounding reason was backwards (long is trimmable, short
isn't; rounding down makes every piece fit and puts the extra on the last one); the tape marks now say
they don't count the blade ("your fence sits about 3/32 short of the first mark") and use the board
after the trim; kerf prints in 32nds (3/32 used to round to 1/8); the red rail names the riving knife,
a push stick under 6", standing out of line, and the guide's base offset; the row reads "fence to
nearest tooth".

**Launch reel (S7 path 3):** sub-20s cut of `PXL_20261019_170651420` (the payoff take), caption carries
16-3/8 / three / 5-3/8 and the one link `https://step427.github.io/dadhax-reels/equal-split.html`.
Path 1 (repost `ig-1019-thirds`) was inside its 7-day read until 10/28; it is the ARC's Fri 10/30 9a repost.

**Audit fills (Tool 14):** `--fill width=16.375 pieces=3 kerf=0.125 trim=0 callName=Sam` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
→ PASS WITH WARNINGS (LONG only), 870 words / 4823px, 5.9 screens (after the silva fixes): shorter than Tool 13 (1132 / 6974)
because it is one short form. `intro_audit.py` PASS, 268 words before the ask, you-density 0.060.

Chain: 13 → **14** → 04. Toolbox card 14 live, 15 "in the shop", index "Fourteen free tools" + "New this
week" → 14, titleblocks 07–14 read "of 14" (01–06 unchanged). `log.html` untouched (generated by
`build_log.py`).

## Tool 15 — The Wound Map (built 2026-11-01 by `dadhax-weekly-tool`, ships Tue 11/3)

`wound-map.html`. Nick's call 10/28 ("feels like a nicksdadhax tool for next week"), and council pick 11/01 on its own (83.2; next Past Fine 67.2; brief `_tools/council/briefs/BRIEF-2026-11-01.md`; gate still DISTRIBUTION). The implementation layer of `ARC-2026-11-01` ("what are you fixing?", easter egg the word **fix**). Eleven voices x three moves (toward / against / away), tapped, never typed: output is the alarm + need, what the move can look like, shadow, purpose, one action dated today+7. Action = the voice's outward act + the move's `how` clause. Data comes from the private Wound Map research (Rook `08 - Life/Core pains and core purposes — research map.md`, Part 4); the 11-row grid is a synthesis and the page says so. The page loads with Nick's own pick (worth + away) as the worked example, so output is on screen before a tap.

Design-against from the council dissent, keep these: every result reads as a voice you've heard, never who you are; the off-ramp (not a diagnosis, 988, 911) sits ABOVE the output and prints; the page ends on one action. **No "I buy houses" block on this page, on purpose:** selling under "It's gone" is the wrong next thing for someone in a bad week. This overrides the 8/9 tail rule for this page only. The AI prompt forbids diagnosing and routes to 988.

Story beat is Nick's own words only, checked against the transcripts `PXL_20261030_171112997` (7:54 worthiness, 10:12 "oddly just very hard", 15:12 invisible), `175126549` (too much, tried to be little) and `182559540` (41:47 "because I'm fixing something"), cleared by his 10/30 chat OK per the editor briefs; nothing about family. Links only: posted `ig-1010-butterfly`. Fact-check 11/01: Horney, schema coping styles, Adler, Staub and Vollhardt 2008, McAdams and Guo 2015, and 988 call/text 24/7 all verified against the linked or official pages.

**Launch reel (S7 path 1):** re-cut of posted `ig-1010-butterfly.mp4` "Help the person you were 5 years ago" (source_raw `PXL_20261009_162728289.mp4`; 7-day read clear) under a catalog prefix, one link `https://step427.github.io/dadhax-reels/wound-map.html`. Path 3 fallback: `PXL_20261030_175126549` + `175418778` ("too much"), rotate the first 90 degrees; both sit under `held` in loop-state.

**Audit fills (Tool 15):** `--fill callName=Sam` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
The voice and move pickers are buttons, not fillable; the worked example expands the real output. `intro_audit.py` warns "no concrete number before the first input": the proof here is the worked example, not a figure, and a made-up figure would be worse.

Chain: 14 → **15** → 01 (the voice leads into the why). Toolbox card 15 live, 16 "in the shop", index "Fifteen free tools" + "New this week" → 15, titleblocks 07–15 read "of 15". `log.html` untouched (generated).

## Tool 16 — The If-Then Card (built 2026-11-08 by `dadhax-weekly-tool`, ships Tue 11/10)

`if-then-card.html`. Council pick 11/08 (88.5; next Past Fine 67.2; brief `_tools/council/briefs/BRIEF-2026-11-08.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-11-08` ("make the plan on a good day", easter egg **if … then**). Four tap groups (warning lights, up to three hard moments, a reset per moment from one shared menu, the floor) plus two names; output is a 3x5 card: lights, if → then lines, floor, people, a fixed tripwire row (two weeks of bad sleep or dread → doctor; not safe → 988), and a first-Monday review date. Layout follows the verified research skeleton in Rook `05 - Reference/Resiliency Plan — research (2026-11)` (if-then planning, WRAP warning signs + floor, APA people + help line); the menu is a synthesis and the page says so. Loads with Nick's own public line (jaw clenches → 10 push-ups) so the card is on screen before a tap.

Design-against from the council dissent: the 988 / doctor line sits ABOVE the output and is a fixed row ON the card, never optional; it is a wellness card, never a crisis plan; the review line says "cross out what didn't help." **No "I buy houses" block, on purpose**, same reason as Tool 15: someone in a hard week does not need a sell pitch. Nick's personal card (Rook `08 - Life/Resiliency Plan — Nick (card)`) is private and nothing from it is on the page beyond what he said in the posted reel; family is out.

Story beat is Nick's own words only: posted `ig-1105-rplan` "Robot mode? My if-then fix: 10 push-ups" (raw `PXL_20261104_144803655`, 0:39 "have a resiliency plan, hard days come, hard moments come"; caption: decent day / hard one, jaw clenches → 10 push-ups, "back into my body instead of floating out in outer space"), and his on-camera offer to share his plan (317–345s), told as fact, with no DM promised. Podcast guest and host are not named on the page. Fact-check 11/08 against the research note (verified 11/04): Gollwitzer and Sheeran 2006, 94 tests, d = .65 ("medium-to-large"); WRAP and APA links; 988 call/text 24/7 (verified 11/01).

**Launch reel (S7 plan, path 3):** path 1 repost of `ig-1105-rplan` is inside its 7-day read until 11/12 (it is the ARC's Fri 11/13 1p repost). So: a sub-20s cut of `PXL_20261104_144803655` 107–169s ("if you share your problems, people want to help") = the card's "my people" row; transpose=2; never the 317–345s DM offer; the quoted coach stays unnamed. One link `https://step427.github.io/dadhax-reels/if-then-card.html`.

**Launch reel (as shipped, 11/10):** S7 was already satisfied: `ig-1108-people.mp4` (raw `PXL_20261104_144803655`, Sam POST 11/08, arc_slot "Tue 11/10 first open") posted 2026-11-08 20:39 because `publish.py` ignores `earliest`, so it ran ~35h ahead of the ship and pointed at a 404 until the deploy landed. The ship-day cut `ig-1110-people` was Sam KILL (duplicate) and was not queued. The 11/10 ship deploy (29865b7) failed on GitHub's side ("No artifacts named github-pages"); this commit re-triggers it.

**Audit fills (Tool 16):** `--fill callName=Sam callName2=Pat then0=2` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
The light, moment and floor pickers are buttons, not fillable; the worked example renders the full card on load. → PASS WITH WARNINGS (LONG/DENSE only), 969 words / 5321px, 6.6 screens: Tool 15 parity (937 / 6.6). `intro_audit.py` PASS WITH WARNINGS, you-density 0.069; it warns "no concrete number before the first input" although the dek carries 94 tests and 10 push-ups (its number pattern misses them; the proof is also the worked example).

Chain: 15 → **16** → 01. Toolbox card 16 live, 17 "in the shop", index "Sixteen free tools" + "New this week" → 16, titleblocks 07–16 read "of 16". `log.html` untouched (generated).

## Tool 17 — Gridiron Power-Up (built 2026-11-15 by `dadhax-weekly-tool`, ships Tue 11/17)

`gridiron/` (its own full-screen app, live and hidden since 11/09; source `OneDrive/Desktop/Claude_Code/gridiron-power-up/`, design notes `GAME-DESIGN.md`). **Pinned by Nick 11/09, not a council pick.** The implementation layer of `ARC-2026-11-15` ("It's caught, not taught", easter egg the word **catch**). No titleblock or tail inside the app, on purpose: it is not a sheet page. This branch only: toolbox card 17 (18 "in the shop"), `noindex` removed from `gridiron/index.html`, `gridiron/` added to `sitemap.xml`, and the `.sync` line 12px → 13px (audit TINY TEXT floor; same change committed in the source folder).

Privacy as built (GAME-DESIGN.md): everything stays on the phone, the offline listener never sends audio, no child's name or photo in the code, kids type their own player name. GAME-DESIGN.md also says going public "needs a children's-privacy attorney first (COPPA)"; Nick's 11/09 pin overrides the hidden status, and the attorney read is flagged for him in the 11/15 journal line.

**Launch reel (S7 plan):** no Gridiron footage exists and a kid on camera is cut by default. Path 1 candidate is a catalog re-cut of posted `ig-0906-caught` (raw `20260813_153610`, "Stop teaching. Start being worth catching.") with one link `https://step427.github.io/dadhax-reels/gridiron/`; if Sam won't POST it, ship with no reel and journal it.

**Audit fills (Tool 17):** `--fill nameIn=Rookie numIn=7` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
→ PASS (205 words, one screen; it is an app). The audit record lands in `Rook/_tools/web/audits/` because `gridiron/` has no `audits/` folder; ship_gate reads that fallback.

Chain: 16 → **17** (the app has no tail, so the chain ends here until Tool 18 links back to 01). Toolbox card 17 live, 18 "in the shop", diy "Seventeen free tools" + newest → Gridiron, index lane tile "17 free tools", titleblocks 07–16 read "of 17". `log.html` untouched (generated). Unmerged `origin/ccr-03dc237b-hzbjjz` (11/14) carries newer Gridiron work (faster pocket listener, hold-to-fix buttons, drill cartoons) that is NOT on this branch.

## Tool 18 — The Five-to-One Week (built 2026-11-22 by `dadhax-weekly-tool`, ships Tue 11/24)

`five-to-one.html`. Council pick 11/22 (85.4; next The 20 Questions 68.5; brief `_tools/council/briefs/BRIEF-2026-11-22.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-11-22` ("bank it before you need it", easter egg the word **deposit**). Pick one person (role tap + optional first name), tap three to five deposits from an eight-item menu; output is a numbered deposit plan, a seven-day tally (tap a number when you make the deposit, +/− withdrawals per day) and a live ratio ("on track" at 5:1 or better). Loads with Nick's five from the reels (hello ritual, goodbye ritual, 20-second hug, really listen, feel it with them) so the plan is on screen before a tap; the tally starts empty because Nick's own counts don't exist and are not invented.

Design-against from the council dissent: the unsafe-relationship rail (DV hotline 1-800-799-7233 / text START to 88788, 988, 911) sits ABOVE the output; the copy never says five deposits are owed to anyone; relationships are generic, nothing about Nick's family or marriage; the six-second kiss from the raw is left out on purpose. The 20-second hug is not attributed to a Gottman study (the editor brief flags it as a UNC oxytocin finding). **No "I buy houses" block**, same reason as Tools 15–16.

Story beat is Nick's own words only: raw `PXL_20261118_191232294` (0:55 "there are practices. That's the hard and fast rule"; 7:08 "compound it over time, just like interest in your bank account") and the posted captions of `ig-1119-ratio` ("I've read Fight Right by the Gottmans"), `ig-1119-hug`, `ig-1119-emp`, `ig-1121-rit`. Fact-check 11/22: the Gottman Institute page ("The Magic Relationship Ratio, According to Science") says the 5:1 is positive-to-negative interactions during conflict in stable, happy marriages; the page says the research is on couples and uses it as a rule of thumb. DV hotline 1.800.799.7233 and "START to 88788" verified on thehotline.org 11/22; 988 verified 11/01.

**Launch reel (S7 plan, path 3):** path 1 reposts are inside their 7-day read (ratio/hug/emp posted 11/20–11/21), path 2 pending `ig-1121-rit` posts before ship day. So: a new sub-20s cut of `PXL_20261118_191232294` 0:00–0:58 (hook → "there are practices. That's the hard and fast rule"), the one span of the take not yet posted; end far before 7:56 (kid-voice flag). One link `https://step427.github.io/dadhax-reels/five-to-one.html`.

**Audit fills (Tool 18):** `--fill personName=Sam` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
The who, deposit and tally controls are buttons, not fillable; the worked example renders the full plan and week on load. → PASS WITH WARNINGS (LONG only), 899 words / 5882px, 7.2 screens: near Tool 16 parity (969 / 6.6).

Chain: 17 (no tail) → **18** → 01. Toolbox card 18 live, 19 "in the shop", diy "Eighteen free tools" + newest → Five-to-One, index lane tile "18 free tools", titleblocks 07–16 read "of 18", sitemap entry added. `log.html` untouched (generated).

## Tool 19 — Ask Again (built 2026-11-29 by `dadhax-weekly-tool`, ships Tue 12/1)

`ask-again.html`. Council pick 11/29 (84.3; next The 20 Questions 68.5; brief `_tools/council/briefs/BRIEF-2026-11-29.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-11-29` ("it said it can't, ask again", easter egg the phrase **ask again**). Two optional lines (what you asked, what it said) and eight taps for what's on your side; output is the four-question check (can't or not set up yet / what's on your side / the bridge / is the bridge yours to use) and a copyable second ask that makes the AI list what it can reach, offer up to three ways least-setup first, and stop and flag anything touching passwords, payments, bank or card logins, someone else's account, or a site whose terms ban automated tools. Loads with Nick's own example (Claude + Grok Bot, laptop + phone plugged in + the app on the laptop) so the output is on screen before a tap.

Design-against from the council dissent: the stop-and-flag rail sits ABOVE the output and is written into the copied prompt; no company is named in it; no adb or developer-mode how-to on the page; nothing claims Claude and Grok Bot "work together" (not shown on camera; the page keeps his hedge "let's see what happens with it"). The four questions and bridge list are labelled as Nick's synthesis. **No "I buy houses" block**: wrong next thing on an AI page.

Story beat is Nick's own words only: raw `PXL_20261127_020814641` (0:00 "when I'm talking to my AI interface and it tells me I can't do something", 0:58 "actually, you already did", 2:18 "Both Claude and Grok Bot told me that they couldn't talk to each other", laptop + phone plugged in + Grok app on the laptop, 3:09 "So that's cool. Let's see what happens with it") and posted titles `ig-0810-web` ("I built a website from my pocket") and `ig-0912-mudroom` ("Never coded. It drew the plan."). The coach and the call are not named; the Doc Brown line is left off the page.

**Launch reel (S7 plan, path 3):** held cut `Rook/_tools/reels/held/ig-1127-grk/ig-1127-grk.mp4` (18.6s, raw `PXL_20261127_020814641`; Sam FIX x3, the r3 fix applied after the round cap and never re-reviewed). One more Sam pass on the fixed file, new caption with ONE link `https://step427.github.io/dadhax-reels/ask-again.html`, no "now talking" claim, no film footage. If Sam won't POST it: the unused beat 148.2–161.2 ("Claude drives my laptop... drive the Grok Bot app"), KIDS frame check first, end before 2:09.

**Audit fills (Tool 19):** `--fill askText=Rename every photo in my trip folder saidText=I can't see your files` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
(Pass each value as one quoted argument: `"askText=Rename every photo in my trip folder" "saidText=I can't see your files"`.) The side-taps are buttons, not fillable; the worked example renders the full check and second ask on load. → PASS WITH WARNINGS (LONG/DENSE only), 997 words / 5148px, 6.3 screens: Tool 16 parity (969 / 6.6). `intro_audit.py` PASS WITH WARNINGS; it warns "no concrete number before the first input" although the dek carries "a 4-question check" (its pattern misses it; the proof is the worked example).

Chain: 18 → **19** → 01. Toolbox card 19 live, 20 "in the shop", diy "Nineteen free tools" + newest → Ask Again, index lane tile "19 free tools", titleblocks 07–18 read "of 19", sitemap entry added. `log.html` untouched (generated).

## Tool 20 — Fix It First (built 2026-12-06 by `dadhax-weekly-tool`, ships Tue 12/8)

`fix-first.html`. Council pick 12/06 (87.6; next Ask Again 84.3, already shipped and now off the shelf, then The 20 Questions 68.5; brief `_tools/council/briefs/BRIEF-2026-12-06.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-12-06` ("before you buy it new, fix it first", easter egg the phrase **already in the room**). Tap one of seven things you're about to replace (saw blade, miter saw out of square, kitchen knife, soft-close drawer, gap needing filler, drill pencil-sharpener attachment, laser/tape giving different numbers) or "Something else"; optional symptom line and the price of a new one. Output: the fix-first steps, a "when to buy" line, what you keep, and a link to the reel the fix came from. Below it the four-question check (dirty / out of adjustment / dull / already in the room?), a copyable "before I buy" AI prompt, and the boulder question. Loads with Nick's smoking blade so the steps are on screen before a tap; the price box starts empty because Nick never said what a blade costs and the page doesn't invent it.

Every fix is Nick's own caption wording from a posted reel: `ig-0908-blade` (+ `ig-yt-blade` for the soak), `ig-1007-miterfence`, `ig-1009-knives`, `ig-1004-laundry3`, `ig-1006-woodfiller`, `ig-1019-pencil`, `ig-1018-measure`. Design-against from the council dissent: the power-off/glasses rail sits ABOVE the output and the red lines sit inside every blade, wire-wheel and fence step; the fence cut is labelled warranty-ending and irreversible, and the heat attempt is labelled "don't copy"; the page says a fix doesn't always work. The four questions are labelled as Nick's synthesis. **No "I buy houses" block**, same reason as Tools 15–19.

**Launch reel (S7 plan, path 1):** repost of `ig-1004-laundry3` (soft-close "That doesn't sound good", 15.2s, posted 10/7, outside every 7-day read), recovered from git history and renamed with the `ig-diy-` catalog prefix; new caption with ONE link `https://step427.github.io/dadhax-reels/fix-first.html`. The higher-view ties (`ig-1007-miterfence` 12.5K, `ig-1006-woodfiller` 5.4K) are inside the 7-day read of their 12/2 and 12/4 re-cuts on ship day.
**Shipped 2026-12-08 (merge 679011c), launch reel as actually queued:** `ig-diy-drillpencil.mp4`, repost of posted `ig-1019-pencil` (S7 path 1; the makeup sharpener is the egg on camera), opaque closer band 52.6-54.6s "BEFORE YOU BUY NEW / nicksdadhax.com/fix-first" over the old "SEND THIS" card; caption from Sam's FIX round (POST 2026-12-08). The planned laundry3 was dropped: it keeps the daughter's voice and torso, and this routine keeps family out of reels.

**Audit fills (Tool 20):** `--fill newPrice=60 symptomText=smoking in red oak` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
(Pass the symptom as one quoted argument: `"symptomText=smoking in red oak"`.) The thing-picker is buttons, not fillable; the worked example renders the full fix on load. → PASS WITH WARNINGS (LONG/DENSE only), 1009 words / 5402px, 6.7 screens: Tool 19 parity (997 / 6.3). `intro_audit.py` PASS.

Chain: 19 → **20** → 01. Toolbox card 20 live, 21 "in the shop", diy "Twenty free tools" + newest → Fix It First, index lane tile "20 free tools", titleblocks 07–19 read "of 20", sitemap entry added. `log.html` untouched (generated). (`dadhax.html` does not exist in the repo, so `index.html` is still the DadHax home.)

## Tool 21 — Pick Your View (built 2026-12-13 by `dadhax-weekly-tool`, ships Tue 12/15)

`pick-your-view.html`. Council pick 12/13 (84.7; next One Step Out 71.8, then The 20 Questions 68.5; brief `_tools/council/briefs/BRIEF-2026-12-13.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-12-13` ("pick your view, or it picks you", easter egg the phrase **pick your view**). Absorbs the banked Ketchup Test candidate. Tap one of six stories ("everyone's out to get me", "nothing ever works out", "I don't have time", "criticism is all I hear", "it's too late for me", "I'm too comfortable to change") or type your own; optional proof line and your own view. Output: a card (default view struck through, what it keeps finding, the view I pick, three things to spot this week, one move today), a 7-day spot tally (starts at zero; nothing invented), the three questions (what view is running / what part of this is mine / what would I spot), a copyable AI prompt and the boulder question. Loads with Nick's own example ("everyone's out to get me" → "what part of this is mine?", his line from the ig-1212-psp caption).

Design-against from the council dissent: the 988 + DV hotline (1-800-799-7233) rail sits ABOVE the output; "if someone really is hurting you, that isn't a perspective problem"; a hopeless or self-harm line typed into the story or proof box swaps the card for a 988 / 911 box (regex `DANGER`, no reframe given); the AI prompt tells the AI to stop and point to 988 / a professional. The brain-filter line is labelled Nick's simple version, not neuroscience, and named as confirmation bias. The book is never named (profanity in the title). **No "I buy houses" block**, same reason as Tools 15–20.

Story beat is Nick's own words only: posted `ig-1108-ketchup` (raw `PXL_20261106_141548552`: "Honey, where's the ketchup?", "we don't experience life, we experience the life we focus on"), pending `ig-1212-psp` (raw `PXL_20261209_212623918` 0:47 "if you don't choose your perspective, your neurological system chooses your perspective for you"; 1:39 blame on exterior circumstances vs. responsibility), `ig-1212-nth` (raw `PXL_20261209_153830480` 0:13 "the worst thing you could do is nothing"), `ig-1212-cmf` (comfort line) and posted `ig-0925-focus` ("flip it, and focus on growth"). The views, spot lists and moves are labelled as Nick's synthesis.

**Launch reel (S7 plan):** path 2 if `ig-1212-psp.mp4` (Sam POST 12/12, earliest 12/14) is still pending on ship day: rewrite its caption to ONE link `https://step427.github.io/dadhax-reels/pick-your-view.html`. If it has already posted: path 1, repost of posted `ig-1108-ketchup` (11/8, outside every 7-day read; permalink DdvpKZRj4V9), recovered from git and renamed with a catalog prefix, new caption with the same one link.

**Audit fills (Tool 21):** `--fill ownStory=nobody ever listens to my ideas proofText=got talked over in the meeting again viewText=I get to pick who I share ideas with` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
(Pass each value as one quoted argument: `"ownStory=nobody ever listens to my ideas" "proofText=got talked over in the meeting again" "viewText=I get to pick who I share ideas with"`.) The story chips and tally are buttons, not fillable; the worked example renders the full card on load. → PASS WITH WARNINGS (LONG/DENSE only), 1021 words / 5647px, 7 screens: Tool 20 parity (1009 / 5402). `intro_audit.py` PASS, you-density 0.083.

Chain: 20 → **21** → 01. Toolbox card 21 live, 22 "in the shop", diy "Twenty-one free tools" + newest → Pick Your View, index lane tile "21 free tools", titleblocks 07–20 read "of 21", sitemap entry added. `log.html` untouched (generated). (`dadhax.html` does not exist, so `index.html` is still the DadHax home.)

## Tool 22 — The Hand-Off Note (built 2026-12-20 by `dadhax-weekly-tool`, ships Tue 12/22)

`handoff-note.html`. Council pick 12/20 (85.6; next One Step Out 71.8, then The 20 Questions 68.5; brief `_tools/council/briefs/BRIEF-2026-12-20.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-12-20` ("leave the note, any AI can pick it up", easter egg the phrase **leave the note**). Six text boxes (project in one line, where the files live, done, open, the next step, house rules; done/open split on `;`). Output: a plain-text `HANDOFF.md` note (Where things live / Done / Open / Next step / House rules with "ask before anything that sends, posts, spends, signs or deletes" always first / Never in this note), a copyable prompt for any AI (summarize in three lines, do the next step only, ask before anything irreversible, flag anything private, hand back the updated note), the 3-line test (could a stranger tell what it is / what's open / take the next step without asking you) and the boulder question. Loads with an example modeled on Nick's reel setup (raws in a folder, a queue file, a playbook, a log), labelled as his.

Design-against from the council dissent: the "what never goes in the note" rail (passwords, PINs, API keys, card/bank/account numbers, SSNs, client or patient details) sits ABOVE the output; a `PRIVATE` regex over every box shows a warning box on password/PIN/API-key words, SSN shape, 12–19 digit runs, routing/account numbers (warns, never blocks; engine-checked 12/20: example clean, "tokens" and dates clean). No AI company is favored; the page keeps Nick's hedge that a second AI is weaker ("Is it as powerful as my main setup? No.") and says a note doesn't make a weaker AI stronger. No dollar figure from the sprint (two takes disagree). **No "I buy houses" block**, same reason as Tools 15–21.

Story beat is Nick's own words only: posted `ig-1216-lim` (permalink DhGbw3kiihw; raw `screen-20261215-132530`: hit the five-hour limit 12/15, told a second AI to dive into what it was working on and pick up open tasks, "It found some open tasks and got some things done", "Is it as powerful as my Claude Code setup? No. But the work kept moving", "my work lives in a file structure any AI can access, not locked inside one chat") and the same raw at 3:04 ("I don't know anything about an appropriate file structure"; learned it from free teaching and had his AIs build it). The note format and 3-line test are labelled as Nick's synthesis.

**Launch reel (S7 plan, path 1):** posted `ig-0821-machine` ("No phone for 4 days. It posted anyway.": snippets dropped in a folder, the system posts while he's gone) is the tie outside every 7-day read, but it held ~8% (awt 4.5s of 53s), under the 50% line, so re-cut it under the ceiling with `queue_insert.py --recut-of ig-0821-machine.mp4`, catalog-named, 1p slot, ONE link `nicksdadhax.com/handoff-note`. The best tie, `ig-1216-lim`, posted 12/18 and is inside its 7-day read until 12/25 (arc slot Fri 12/25 1p). Fallback: repost `ig-1119-prompt` (~50% hold). The file-structure take itself was KILLED by Sam (billing page on screen); reshoot card `captures/_archive/2026-12-15/2026-12-15-SHOOT-fs-file-structure.md`.

**Audit fills (Tool 22):** `--fill projText=plan the garage cleat wall whereText=Google Drive folder called Garage doneText=measured the wall; picked the plywood openText=cut list; find the studs nextText=make the cut list for one 8-foot sheet rulesText=keep it under 100 dollars` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
(Pass each value as one quoted argument: `"projText=plan the garage cleat wall" "whereText=Google Drive folder called Garage" "doneText=measured the wall; picked the plywood" "openText=cut list; find the studs" "nextText=make the cut list for one 8-foot sheet" "rulesText=keep it under 100 dollars"`.) The worked example renders the full note on load. → PASS WITH WARNINGS (LONG/DENSE only), 1061 words / 6329px, 7.8 screens: near Tool 21 parity (1031 / 5686); the extra height is the note itself rendered in mono, which is the product. `intro_audit.py` PASS WITH WARNINGS (same "no concrete number" pattern miss as Tool 19; the dek carries "5 short lines").

Chain: 21 → **22** → 01. Toolbox card 22 live, 23 "in the shop", diy "Twenty-two free tools" + newest → The Hand-Off Note, index lane tile "22 free tools", titleblocks 07–21 read "of 22", sitemap entry added. `log.html` untouched (generated). (`dadhax.html` does not exist, so `index.html` is still the DadHax home.)

## Tool 23 — Give It an Address (built 2026-12-27 by `dadhax-weekly-tool`, ships Tue 12/29)

`address.html`. Council pick 12/27 (87.0; next One Step Out 71.8, then The 20 Questions 68.5; brief `_tools/council/briefs/BRIEF-2026-12-27.md`; gate still DISTRIBUTION with nothing built-unshipped, so the winner was built). The implementation layer of `ARC-2026-12-27` ("give it an address", easter egg **an address**). Up to three piles (name, shape, how often used; native selects) → one spot each on an SVG garage-wall map, the matching reel, ONE pile for this Saturday, a list to copy or print, and a photo prompt for any AI. Loads with three piles from Nick's reels, labelled as the example. "Can't remember" = out of the house.

Design-against from the council dissent: three piles max and the page ends on one Saturday move, never a system; every address carries its safety line and the studs/tipping rail sits ABOVE the output; no weight ratings anywhere. Fuel, propane, solvents, paint, chemicals and guns are refused by the shape option AND by the `RISKY` name regex (engine-checked: "old gas", "paint cans", "fuel" caught; "paint brushes", "glue guns", "gas snow blower" not). Silva review 12/27: FIX, all applied (roof trusses, tall tools tipping, blades and tines, heaviest totes low, "leaned" not "flat"). Saturday order: refused items, then what leaves, then leaning sheets (tip hazard), totes, bikes, heavy, long, hooks, small. **No "I buy houses" block**, same reason as Tools 15–22.

Story beat is from Nick's own published reels only: `ig-yt-garage` (DhI9O2Sqnut: three-car garage, zero cars, "guilty as any shop troll", eight months, one weekend, the toy tractor), `ig-diy-pvcscraps` (Dcbx2c7D2R6: "the scrap wood finally has an address"), `ig-1215-clt` ("90% of my garage is hanging on a French cleat"). Methods link to `ig-1226-toterack`, `ig-yt-cleatstore`, `ig-1116-holders`, `ig-yt-bikerack`, `ig-1116-zipties`, `ig-diy-canoe`. The sorting rules are labelled as Nick's own.

**Launch reel (S7 plan, path 1):** repost of posted `ig-1116-holders` ("2 cleat holders that skip the shed", 17.4s, 56% hold, last posted 11/17; src_commit ddd1ab5e) as `ig-diy-twoholders.mp4`, Tue 1p catalog slot, ONE link `nicksdadhax.com/address`. Fallback: `ig-yt-cleatstore` (51% hold, posted 11/04). Everything else on the theme ran inside the last month.

**Audit fills (Tool 23):** `--fill p1=Christmas totes s1=tote f1=year p2=Leaning plywood s2=sheet f2=month p3=Yard tools s3=hook f3=week` — every input the page needs set before its real output exists on screen. Date inputs take `+Nd` (resolves to today+N, never rots). Never a real person's name or a sensitive number.
(Pass each value as one quoted argument: `"p1=Christmas totes" s1=tote f1=year "p2=Leaning plywood" s2=sheet f2=month "p3=Yard tools" s3=hook f3=week`.) → PASS WITH WARNINGS (LONG/DENSE), 1085 words / 5545px, 6.8 screens: Tool 21/22 parity. `intro_audit.py` counts 567 words before the first input because the boxes are built in script; on screen they sit right after the story.

Chain: 22 → **23** → 01. Toolbox card 23 live, 24 "in the shop", diy "Twenty-three free tools" + newest → Give It an Address, index lane tile "23 free tools", titleblocks 07–22 read "of 23", sitemap entry added. `log.html` untouched (generated). **Toolbox hit the 7000px cap at 23 cards** (7072px FAIL), so card padding and line-height were tightened; the grouping planned under "Navigation" is due before it fails again.

⚠️ **Never run `audit_headless.py` twice at once in one folder.** It writes fixed-name `_audit-*.html` files beside the page, so parallel runs record one page's result under another page's name (caught 12/27: it would have passed the failing toolbox). Parallel lanes need one folder copy each.

## The hub revamp (shipped 2026-11-11, Nick: "Ship it")

nicksdadhax.com now opens on **Nick's face** (`nick.jpg`, cropped from Drive `07_Content/DADHAX-PROFILE-PIC.jpg`), "Here's me. Here's what I'm working on.", and **three lane tiles**: DIY (`diy.html`), AI (`ai.html`), Real estate (`realestate.html`), plus the kits shelf (`kits.html`). Shared styles in `hub.css` (same tokens and yellow grammar; site.css still owns nav and CTA rows).

- `diy.html` is the old homepage story, word for word. The `#tools`/`#houses` hash redirects moved to the new `index.html`.
- `ai.html` shows the Launch page's published prices only (Blueprint $750, Kit $2,500, Partner $450/mo) and closes on Nick's buy-back-your-time line; its one yellow button goes to `launch/#packages`. The welcome box on the top tier is a slot: no price, book not named.
- Every lane has a **free starter kit** slot and a **what's coming** slot. None of those kits exist yet; the cards say "coming soon". Never mark one open until the file is real.
- **The list:** `index.html` posts to the Website Forms Apps Script as `form:'dadhax'`, gated by `LIST_LIVE=false` until that entry exists. `?list` shows the form for testing. `?slots` on any hub page shows the hidden video slots.
- Kit checkout structure and the welcome-box pressure test: `OneDrive/Desktop/Claude_Code/dadhax-hub/KIT-CHECKOUT-MEMO.md` (not in this public repo).
- **Owed:** the 16 tool pages, toolbox, log and houses still carry the old four-chip nav. Their Home chip now opens the hub, but a sweep to the five-lane nav is due.
- Audit 2026-11-11: all five PASS (`audits/*-<sha>.json`). `index.html` was audited collapsed because the form is hidden while the list is off; re-audit with `--fill` once `LIST_LIVE` flips.

## The light direction (AI page shipped 2026-11-11, Nick: "Ship it")
Nick found the dark, grid-lined, all-caps-mono look hard to read ("so blocky... more noise").
Benchmarked 9 AI-service pages (memo: Claude_Code/dadhax-hub/research/ai-page-benchmark.md); 8 of 9 are light.
- ai.html carries its own inline light tokens (warm paper #FBF8F2, ink #1D1B17, serif headlines,
  mono only for small labels). It does NOT use hub.css. Yellow #FFC629 = the highlighter on one
  hero word + numbered step circles; buttons are dark pills.
- Order: face + promise + video, proof line (real counts only: reels from queue.json, tools, Christie's site),
  what we hand off, three steps, priced packages each with a button, story, free path, FAQ, close.
- Phone: sticky "Packages / Book a call" bar under 820px.
- Length: 6881px, right under the 7000px audit cap. Adding a section means cutting one.
- Next: index, diy, realestate, kits move to the same light tokens (pull them into hub.css when they do).

## Light lanes (shipped 2026-11-12, Nick: "Ship it")
hub.css now carries the light tokens (paper, ink, serif, dark pills); index, diy, realestate and kits use it. ai.html keeps its inline copy.
- Each lane gets one accent color, used narrowly: DIY = chalk-line blue #2B5C8A on measurements only; real estate = old-house brick on money that went out; AI = the yellow highlighter. Front-page tiles carry the three colors.
- DIY: real garage frames from the 9/07 cleat takes (diy-hero/hanger/sketch.jpg), tape-measure rules between sections, graph paper on plan cards, kraft on kit cards, "My shop rules" (3 PT rules). Benchmark: Claude_Code/dadhax-hub/research/diy-page-benchmark.md.
- Real estate: One Old House deal card in the log's own wording (bought in the 130s, all-in mid-260s, appraised 290, "Buyer walked · still own it"). No income claims, no "invest with me" (FTC). Benchmark: realestate-page-benchmark.md.
- Hidden until shot: house before/after photos, cleat-wall tour video (`?slots` shows them).
- Audit 2026-11-12: ship_gate 5 of 5 clear; index still audited collapsed (list off).

## Legal + security check (2026-11-12, from a reel Nick flagged)
Checklist lives in `~/.claude/skills/service-site/LEGAL-SECURITY.md`. nicksdadhax.com against it:
- Clear: no cookies, no analytics, no third-party scripts, no live checkout, no reviews, own photos, HTTPS forced (http 301s), tools say "nothing leaves your device", form has a honeypot.
- **Gap 1, blocks LIST_LIVE:** no privacy page. Draft at `Claude_Code/dadhax-hub/privacy-DRAFT.html`. Ship it with the list, link it in the footer and under the consent box. Every list email needs a postal address (PO box OK, CAN-SPAM).
- **Gap 2:** PT/health tools (wound-map, neuroplasticity, toolbox, the DIY body pages) have no "education, not medical or PT advice; not a patient relationship" line. Wound-map already says "not a diagnosis".
- **Gap 3, before kits sell:** terms + refund line at checkout. Cleat/build plans need a safety line (studs, rated loads, own risk).
- Watch: houses.html "I buy houses". Fine as a principal buyer; get an attorney read before any assignment-model ads (Minn. Stat. 82.55).
- Security: GitHub Pages can't set headers. Registrar/Cloudflare/GitHub need 2FA on (Nick to confirm).

**Audit fills, back-filled 2026-12-15 (BUILD-QUEUE #45; radios/checkboxes take `id=1` since audit_headless learned `.checked` the same day):**
- Tool 09 `cabinet-run.html`: `--fill wall=93.75 ceil=108 filler=1.875 wleft=34.1875 wwidth=25.3125 whead=83.5 wsill=59 callName=Sam` (expanded: PASS WITH WARNINGS, 8.1 screens).
- `decision-forcer.html`: `--fill rev-yes=1 info-no=1 days=90 times=3` (expanded: PASS WITH WARNINGS, 7.4 screens).
- `stop-block.html`: `--fill "cut=phone at the dinner table" "cost=twenty minutes and a short temper" "when=6:15pm, kitchen" t1=1 "blockdesc=the phone lives on the mudroom charger from 6 to 8" installday=Monday s1=1 s2=1 s3=1 s4=1 callName=Sam` (expanded: PASS WITH WARNINGS, 8 screens).
None FAILs expanded, so no live defect; all three carry the LONG/DENSE warnings.

## The prompt list — `prompts.html` (live 2026-12-31, Nick's ask on camera)

Nick, in the 12/31 take: make a list "of our most used prompts or the most useful prompts for people starting with AI" at elementary, high school and college level. Linked from `ai.html` (card in the free section + hero note).

- **Never hand-edit it.** `Rook/_tools/web/build_prompts.py` holds the 21 prompts in one list and writes three files: `prompts.html` (people), `prompts.txt` (plain text) and `llms.txt` (tells a visitor's AI what is on the site; he tells viewers their AI can read it). Change the list, re-run, ship.
- The "about 2,650 messages" line is a count of his own messages to Claude, 9/2 to 12/31/2026, sorted by rough keyword match. Re-count before raising the number.
- One level shows at a time so the phone page stays under the 7,000px cap; with scripts off, all three show.

## The 3D-print list — `prints.html` (live 2027-01-01, Nick's ask)

Nick: "a compiled list of files for free access for our audience", any 3D print for DeWalt, Milwaukee, Ryobi or Makita. Linked from `diy.html`, `kits.html` and `llms.txt`. Bonus page, not a numbered tool.

- **Never hand-edit it.** `Rook/_tools/web/build_prints.py` holds the 30 files in one list. Change the list, re-run, ship.
- **Link, never re-host.** The files belong to their makers and most licenses bar selling. Brand names in plain text, no logos.
- Left out on purpose: battery power adapters, blade guards, circular-saw bolt-ons. The note on the page says he hasn't printed these; change that line only when he has.
- One brand shows at a time so the phone page stays short; with scripts off, all four show.
