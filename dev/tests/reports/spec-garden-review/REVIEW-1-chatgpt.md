# **Independent review — Whole Garden: function and efficacy**

**Queue:** [REVIEWS.md](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/REVIEWS.md?utm_source=chatgpt.com)\
**Branch:** `main`\
**Review:** 1\
**Review date:** 6 December 2026

The first item waiting for ChatGPT is **Whole Garden: function and efficacy**. The Encounters proposal is awaiting your approval of Claude's reconciliation register, so I will leave it untouched.

**Documents inspected:** [Review brief](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/dev/tests/reports/spec-garden-review/REVIEW-BRIEF.md?utm_source=chatgpt.com), [review prompt](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/dev/tests/reports/spec-garden-review/PROMPT-FOR-CHATGPT.md?utm_source=chatgpt.com) and [review log](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/dev/tests/reports/spec-garden-review/LOG.md?utm_source=chatgpt.com). No previous review registers exist in this folder.

**Version verified:** Repository VERSION file confirms `2026.12.05`. Main is currently at `d0a4e15`, updating the review queue.

**Evidence limitation:** The live website could not be opened through my web access. No screenshots were supplied. I have inspected the actual repository source, including the map construction, interface, card renderer, accessibility provisions and regression tests. I will not pretend to have experienced the rendered website.

# **Review 1 — Function, efficacy, beauty and educational value**

## **1. First impression and beauty**

| Area                     | Status | Finding                                                                                                                                                                                           | Based on                                                                                                                     | Suggested change                                                                                                                      | Effort |
| ------------------------ | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1.1 Visual identity      | PASS   | The architectural metaphor, restrained palette, typography and geometric ornamentation constitute a coherent visual identity. This is more distinctive than a conventional educational dashboard. | REPO — [README](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/README.md?utm_source=chatgpt.com), build.py | Preserve the existing design language.                                                                                                | S      |
| 1.2 Beauty               | QUERY  | The source demonstrates deliberate craftsmanship, including individually constructed spire crowns. Whether their rendered appearance is genuinely beautiful cannot be established from code.      | REPO — build.py                                                                                                              | Assess the six screenshots specified in the brief before proposing aesthetic changes.                                                 | S      |
| 1.3 First thirty seconds | QUERY  | There are twelve navigation tools, several architectural terms and multiple interaction modes. A newcomer may struggle to identify the first meaningful musical action.                           | REPO — template.html, lines 712–725                                                                                          | Test whether an unfamiliar visitor can find and hear a piece within thirty seconds.                                                   | S      |
| 1.4 Visual restraint     | PASS   | The map suppresses distant labels and dims unrelated connections when a web is selected. This demonstrates a sensible hierarchy of information.                                                   | REPO — template.html, lines 19–35                                                                                            | Retain progressive disclosure rather than displaying more permanent labels.                                                           | S      |
| 1.5 Mobile typography    | FAIL   | Mobile navigation labels are explicitly styled at 7px, with the title at 10.5px. These are poor readability defaults for an educational interface.                                                | REPO — template.html, lines 303–309                                                                                          | Improve mobile label legibility and consolidate navigation only where necessary.                                                      | M      |
| 1.6 Artistic integrity   | QUERY  | Architectural decoration could become visually dominant at the expense of musical relationships. I cannot establish whether this actually occurs.                                                 | DESCRIPTION / REPO                                                                                                           | Compare the resting Garden and a selected web at identical zoom levels. The musical information should remain visually authoritative. | S      |

The Garden does not need to resemble a standard educational application. Its unusual identity is an asset. The danger is allowing that identity to become an obstacle to entry.

## **2. Metaphor and symbols**

### **Assessment of the symbolic vocabulary**

Conceptual schematic of the existing symbolic system — not a screenshot or proposed redesign.

**Time, spires and lanterns**

The central organising structure.

Essential

**Gold and green relationships**

The map's historical argument.

Essential

**Styles as light and forms as bands**

Valuable for understanding music across categories.

Secondary

**Lenses and events**

Purposeful analytical perspectives.

Secondary

**Stars, windows and ornamental terminology**

Their value depends on whether newcomers understand them.

Test

| Area                      | Status | Finding                                                                                                                                                                                                            | Based on                                           | Suggested change                                                                 | Effort |
| ------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------- | -------------------------------------------------------------------------------- | ------ |
| 2.1 Time rising           | PASS   | Time rising through architecture is memorable and gives historical development a spatial identity.                                                                                                                 | DESCRIPTION                                        | Retain.                                                                          | S      |
| 2.2 Spires and minarets   | PASS   | The hierarchy makes a large musical taxonomy navigable.                                                                                                                                                            | DESCRIPTION / REPO                                 | Retain the architectural terms with their ordinary musical equivalents.          | S      |
| 2.3 The commons           | PASS   | Placing oral and vernacular music centrally rather than beneath an artistic hierarchy is a substantive strength.                                                                                                   | DESCRIPTION / REPO — Guide                         | Preserve its continuing presence throughout history.                             | S      |
| 2.4 Taxonomic precision   | FAIL   | The Guide describes lanterns as forms, but the implementation also accommodates styles, regions and other kinds of musical subject. The apparent consistency of the metaphor conceals inconsistent classification. | REPO — card.js, lines 295–297, 320–328             | Establish consistent umbrella terminology without removing the lantern metaphor. | M      |
| 2.5 Styles and form bands | PASS   | These recognise that style and musical structure are not confined to one performing medium or family.                                                                                                              | REPO — card.js, lines 320–328                      | Retain.                                                                          | S      |
| 2.6 Lenses                | PASS   | Lenses permit multiple readings of the same historical material without duplicating the underlying map.                                                                                                            | REPO — template.html, lens implementation          | Retain.                                                                          | S      |
| 2.7 Relationship language | FAIL   | The card uses “Borrowed from” where the Guide defines the relationship as “influenced”. Borrowing is a more specific historical claim than influence.                                                              | REPO — card.js, line 415; template.html, line 1396 | Reconcile relationship terminology across the map, cards and Guide.              | S      |
| 2.8 Symbol accumulation   | QUERY  | The system contains several layers of architectural and botanical terminology. Each has a purpose, but their combined cognitive burden is untested.                                                                | DESCRIPTION                                        | Test unaided comprehension before removing any symbols.                          | S      |

**Judgement:** No symbol should be removed simply because the system is elaborate. Complexity is justified when it reveals a musical relationship that would otherwise remain invisible.

## **3. Function and interaction**

The implementation is considerably more developed than a simple interactive timeline. Journeys, glossary collection, analytical lenses and composer threads provide meaningful ways of interacting with the material.

| Area                           | Status | Finding                                                                                                                                                                               | Based on                                          | Suggested change                                                                                                          | Effort |
| ------------------------------ | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------ |
| 3.1 Search breadth             | PASS   | Search covers lanterns, composers, events, works, routes, dances and glossary terms. It is not merely a form-name index.                                                              | REPO — template.html, lines 1280–1297             | Retain this broad search architecture.                                                                                    | S      |
| 3.2 Search instructions        | FAIL   | The README describes search as highlighting a web before opening a card. The actual search result handler opens the card directly. The Guide correctly describes the newer behaviour. | REPO — README; template.html, lines 1292–1293     | Synchronise the documentation with implemented behaviour.                                                                 | S      |
| 3.3 Pin and open               | PASS   | Separating exploration of relationships from reading the card is a sensible interaction model. Search provides a direct alternative.                                                  | REPO — template.html, lines 842–859               | Retain both routes.                                                                                                       | S      |
| 3.4 Trace interaction          | QUERY  | Tracing lines is an original and potentially satisfying way of learning. Shift-hold, touch-hold and pointer precision may impose too much interaction effort for some users.          | REPO — template.html, lines 1195–1201, 1470–1484  | Test with students and users with limited fine motor control.                                                             | M      |
| 3.5 Journeys                   | PASS   | Selecting works, recording observations and sharing a sequence transforms passive exploration into an authored learning experience.                                                   | REPO — template.html, journey implementation      | Preserve as a central educational function.                                                                               | S      |
| 3.6 Glossary                   | PASS   | Students can collect terms and explain them in their own words. This is more pedagogically useful than a conventional static glossary.                                                | REPO — template.html, glossary implementation     | Retain.                                                                                                                   | S      |
| 3.7 Return navigation          | PASS   | Escape steps back from a card to its pinned web and then to the Garden. This is coherent with the layered interface.                                                                  | REPO — template.html, lines 856–859               | Retain and verify consistently across tools.                                                                              | S      |
| 3.8 Browser history            | QUERY  | The hash synchronisation uses `history.replaceState`, rather than creating separate history entries for each meaningful navigation.                                                   | REPO — template.html, lines 1420–1425             | Verify whether browser Back matches users' expectations. Avoid changing it without testing the existing navigation model. | M      |
| 3.9 Mobile map context         | QUERY  | Mobile CSS hides the period gutter, timeline event indicators, breadcrumb and minimap. Alternative navigation exists, but the spatial context may be diminished.                      | REPO — template.html, lines 303–324               | Test whether phone users can identify where they are historically without opening another menu.                           | M      |
| 3.10 External listening        | QUERY  | Opening recordings externally keeps the Garden uncluttered but introduces dependence on third-party websites and school filtering.                                                    | DESCRIPTION / REPO — card.js                      | Test the listening workflow on managed school devices.                                                                    | M      |
| 3.11 Shared-device persistence | QUERY  | Journeys, trails and glossary material are stored in the browser. On shared school devices, students could inherit earlier users' work or lose their own.                             | REPO — template.html, localStorage implementation | Test shared-device workflows and make persistence and export behaviour explicit.                                          | M      |

## **4. Accessibility**

The repository already contains accessibility work. It would be incorrect to report that keyboard navigation, screen-reader support or reduced-motion handling are entirely absent.

However, there are substantive defects.

| Area                               | Status | Finding                                                                                                                                                                                                                                                                 | Based on                                                    | Suggested change                                                                | Effort |
| ---------------------------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------- | ------ |
| 4.1 Keyboard navigation            | PASS   | Arrow navigation, search shortcuts, connection traversal, Enter and Escape are implemented.                                                                                                                                                                             | REPO — template.html, lines 1154–1165, 1458–1467            | Retain.                                                                         | S      |
| 4.2 Screen-reader provisions       | PASS   | The SVG has an accessible description; live regions announce actions and connection traversal.                                                                                                                                                                          | REPO — template.html, lines 710, 739–743, 1467              | Preserve this foundation.                                                       | S      |
| 4.3 Global keyboard interception   | FAIL   | The global keydown handler excludes inputs but does not consistently restrict itself to map focus. Arrow keys can invoke map navigation when a user is interacting with other controls. Some separate handlers mitigate this, but the global scope remains problematic. | REPO — template.html, lines 1154–1165                       | Scope map shortcuts appropriately and test selects, textareas, menus and cards. | M      |
| 4.4 Trail removal                  | FAIL   | The remove control inside a trail button is an `<i>` element with `role="button"` and a click handler, but no independent keyboard activation or tab stop.                                                                                                              | REPO — template.html, lines 1213–1214                       | Provide a separately operable, accessible removal control.                      | S      |
| 4.5 Colour-dependent relationships | FAIL   | Gold parentage, red reaction and green commons links rely substantially on colour for visual distinction. Influence already has a dotted pattern, but other relationship types are not equivalently differentiated.                                                     | REPO — template.html, lines 29–35                           | Introduce restrained non-colour distinctions and retain textual explanations.   | M      |
| 4.6 Reduced motion                 | PASS   | Reduced-motion CSS and camera animation handling are implemented.                                                                                                                                                                                                       | REPO — template.html, lines 330, 799                        | Verify that every animated interaction respects the preference.                 | S      |
| 4.7 Focus visibility               | PASS   | Focus-visible styling is present throughout much of the interface.                                                                                                                                                                                                      | REPO — template.html, lines 295–296 and subsequent controls | Preserve; verify contrast and focus restoration manually.                       | S      |
| 4.8 Text accessibility             | FAIL   | The 7px mobile navigation labels and other very small secondary text create avoidable readability problems.                                                                                                                                                             | REPO — template.html, line 306                              | Establish readable typography at ordinary mobile viewing distances.             | M      |
| 4.9 Touch targets                  | QUERY  | Twelve mobile navigation buttons are arranged in a flexible bottom rail. Their actual usable target dimensions require rendered inspection.                                                                                                                             | REPO — template.html, lines 305–306, 712–725                | Measure targets and test accidental activation.                                 | S      |
| 4.10 Textual alternatives          | QUERY  | A–Z, cards and search offer substantial alternatives to the map. Whether a blind user can independently understand the same historical relationships remains unverified.                                                                                                | REPO / DESCRIPTION                                          | Test a complete learning journey using a screen reader and keyboard alone.      | M      |
| 4.11 Accessible search             | QUERY  | Search results use listbox and option roles and custom keyboard handlers. Correct focus, announcements and selection semantics require assistive-technology testing.                                                                                                    | REPO — template.html, lines 731, 1284–1299                  | Test with VoiceOver and NVDA.                                                   | M      |

Relevant accessibility benchmark: [WCAG 2.2](https://www.w3.org/TR/WCAG22/?utm_source=chatgpt.com), particularly use of colour, keyboard access, focus visibility, target size and reflow.

## **5. Educational efficacy**

This is the most important part of the review.

The Garden's educational value should not be measured by the amount of historical information it contains. It should be measured by whether people become more attentive listeners, more perceptive musicians and more capable of understanding musical relationships.

### **Four audiences**

**The 12-year-old**

Can discover unfamiliar music, associate sounds with forms and develop musical vocabulary.

Main obstacle: finding an achievable starting point without teacher guidance.

**The senior music student**

Can compare works, follow historical relationships, analyse elements of music and develop evidence-based musical observations.

Main obstacle: distinguishing historical evidence from the Garden's interpretative classification.

**The teacher**

Can establish listening routes, set tasks, investigate repertoire and use a shared visual reference in class.

Main obstacle: preparing reliable, accessible listening resources and managing student submissions.

**The curious adult**

Can follow personal interests and discover connections that conventional chronological histories obscure.

Main obstacle: the possibility that school-oriented terminology makes the Garden feel intended primarily for students.

| Area                         | Status | Finding                                                                                                                                                                                                                                                                                                 | Based on                                                                                                                                   | Suggested change                                                                                                    | Effort |
| ---------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- | ------ |
| 5.1 Listening before reading | FAIL   | The ordinary lantern card renders classification, lineage, cultural notices, explanatory text, route information and sometimes style relationships before its Listen section. Cultural notices should remain prior to relevant listening, but the rest contradicts the stated listening-first priority. | REPO — [card.js, lines 288–337](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/card.js?utm_source=chatgpt.com#L288-L337) | Give the initial listening action greater prominence. Keep essential cultural notices before it.                    | M      |
| 5.2 Core repertoire          | PASS   | Core works carry a “Hear this first” designation. A mechanism for prioritising listening already exists.                                                                                                                                                                                                | REPO — card.js, lines 330–335                                                                                                              | Build upon this existing designation rather than inventing another repertoire system.                               | S      |
| 5.3 Listening evidence       | PASS   | The card architecture includes what to hear, elements of music, practical tasks and analytical evidence questions.                                                                                                                                                                                      | REPO — card.js, Learning music section                                                                                                     | Retain.                                                                                                             | S      |
| 5.4 Active music-making      | QUERY  | The card supports practical tasks, but their consistency and musical quality across the complete repertoire have not been established.                                                                                                                                                                  | REPO — card.js                                                                                                                             | Sample practical activities across instrumental, vocal, historical and contemporary subjects.                       | M      |
| 5.5 Nursery                  | PASS   | Authored journeys provide an important alternative to entirely self-directed discovery.                                                                                                                                                                                                                 | DESCRIPTION / REPO                                                                                                                         | Treat the Nursery as a pedagogical entry point, not simply additional content.                                      | S      |
| 5.6 Nursery visibility       | QUERY  | The Nursery is accessed through the Journeys infrastructure rather than appearing as a distinct primary navigation tool. A first-time learner may not discover it.                                                                                                                                      | REPO — template.html, lines 712–725, journey sheet implementation                                                                          | Test discoverability before adding another permanent navigation button.                                             | S      |
| 5.7 Differentiation          | QUERY  | Seed, Shoot and Bloom are appropriate developmental levels in principle. Their actual differentiation cannot be inferred from the names alone.                                                                                                                                                          | DESCRIPTION                                                                                                                                | Evaluate the same musical passage at all three levels for progression in listening, understanding and independence. | M      |
| 5.8 Musical comparison       | PASS   | The relationship map and associated listening material provide an excellent foundation for comparative musical inquiry.                                                                                                                                                                                 | DESCRIPTION / REPO                                                                                                                         | Preserve relationships as an essential teaching mechanism.                                                          | S      |
| 5.9 Analytical terminology   | PASS   | The code explicitly supports “elements of music” and provides curriculum terminology references.                                                                                                                                                                                                        | REPO — card.js, lines 86–100, 349                                                                                                          | Retain this terminology policy.                                                                                     | S      |
| 5.10 Independent learning    | QUERY  | Free exploration is supported extensively. Whether it reliably produces understanding rather than aimless browsing is unknown.                                                                                                                                                                          | DESCRIPTION                                                                                                                                | Compare unaided browsing with a short authored listening journey in a student trial.                                | M      |
| 5.11 Learning assessment     | QUERY  | Journeys and glossary contributions provide potential evidence of learning, but completing stops does not necessarily demonstrate musical understanding.                                                                                                                                                | REPO / DESCRIPTION                                                                                                                         | Assess the quality of students' musical observations rather than only their completion counts.                      | S      |

**Educational judgement:** The Nursery and Journeys are potentially the most valuable developments in the Garden. They supply pedagogical direction without destroying the freedom of exploration that makes the map interesting.

## **6. Honesty and accuracy of the historical model**

There are two fundamental issues here that require particular attention.

### **6.1 Time is not proportionally represented**

The build code allocates each historical period a vertical height according to the number of musical subjects assigned to it, plus a constant. It does not allocate height according to the number of years.

This is directly established by [build.py, lines 21–31](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/src/build.py?utm_source=chatgpt.com#L21-L31).

### **Chronology versus proportional time**

Illustrative comparison only. The period boundaries and right-hand heights are schematic, not measurements of the current Garden.

A non-linear timeline is not inherently inaccurate. It may be necessary for a readable visual map. But the user must understand that equal vertical distances do not necessarily represent equal durations.

That is particularly important given your explicit standard of honest time.

### **6.2 The date of a lantern is not necessarily the origin of a form**

The card renderer already states:

> Dates give the year at least two composers were working in the form; the first experiments usually come a little earlier.

This is a defensible attempt to establish a dating convention, but it is not equivalent to identifying the beginning of a form. It also raises difficulties for anonymous, orally transmitted and gradually emerging musical practices.

| Area                          | Status | Finding                                                                                                                                                              | Based on                               | Suggested change                                                                                                 | Effort |
| ----------------------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ------ |
| 6.1 Chronological scale       | FAIL   | Period heights depend upon content density rather than elapsed time. The Guide explains chronological direction but does not disclose this non-linear scale.         | REPO — build.py, lines 21–31; Guide    | Explicitly communicate the non-linear chronological scale. Do not automatically rebuild it as a linear timeline. | S      |
| 6.2 Dating convention         | FAIL   | The description calls lantern dates the beginnings of forms, while the cards define them using evidence of at least two composers. These are different propositions. | DESCRIPTION / REPO — card.js, line 424 | Clarify and apply the dating convention consistently.                                                            | M      |
| 6.3 Visibility of uncertainty | QUERY  | Approximate and disputed dates may be represented by precise spatial points. Their uncertainty is not necessarily apparent from the map alone.                       | DESCRIPTION / REPO                     | Check whether approximate dates are adequately identified when a lantern is selected.                            | M      |
| 6.4 Historical relationships  | PASS   | The distinction between parentage, influence, later influence and reaction is more sophisticated than a simple chronological family tree.                            | REPO — Guide and connections renderer  | Retain these distinctions.                                                                                       | S      |
| 6.5 Historical causation      | QUERY  | A directional connection can make a gradual, collective or disputed development appear to be a direct causal relationship.                                           | DESCRIPTION                            | Audit a representative sample of relationships for evidentiary strength.                                         | M      |
| 6.6 Reasons for connections   | PASS   | The card renderer already includes explanatory reasons for connections when present in the data.                                                                     | REPO — card.js, lines 413–420          | Do not create a redundant connection-explanation feature. Audit existing coverage instead.                       | S      |
| 6.7 Event causation           | QUERY  | Events appear under the heading “Made possible by”. Not every historical event linked to music necessarily constitutes an enabling cause.                            | REPO — card.js, line 415               | Verify whether the wording is justified for each class of event.                                                 | M      |
| 6.8 Historical progress       | QUERY  | Growth from ground to crown could suggest that recent music represents a culmination or improvement over earlier music.                                              | DESCRIPTION                            | Test whether students read the vertical metaphor as chronology or artistic hierarchy.                            | S      |
| 6.9 Periodisation             | PASS   | The Guide explicitly identifies period boundaries as conventions rather than absolute divisions.                                                                     | REPO — template.html, line 1394        | Retain.                                                                                                          | S      |
| 6.10 Contemporary music       | PASS   | Composer stars provide a means of representing ongoing creative activity rather than implying that musical history has concluded.                                    | DESCRIPTION / REPO                     | Retain the distinction between documented contemporary activity and comprehensive coverage.                      | S      |
| 6.11 Repertoire accuracy      | QUERY  | The stated 1,390 works and 213 lanterns are substantial resources. Their collective accuracy has not been independently verified in this review.                     | DESCRIPTION                            | Use representative, risk-based content sampling rather than drawing conclusions from a partial data export.      | M      |

I consider the chronological scale disclosure the most important historical correction in this review. It concerns how the entire Garden communicates historical information.

## **7. Is the Garden genuinely for everyone?**

The distinction between **universal accessibility** and **universal historical coverage** must be maintained.

A Garden devoted to Western art music can be made accessible to people throughout the world without purporting to represent the musical histories of every culture. Its defined scope is legitimate.

| Area                         | Status | Finding                                                                                                                                            | Based on                        | Suggested change                                                                            | Effort |
| ---------------------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ------------------------------------------------------------------------------------------- | ------ |
| 7.1 Defined cultural scope   | PASS   | The Guide explicitly identifies the Garden as a map of Western art music and acknowledges that other traditions have independent histories.        | REPO — template.html, line 1393 | Preserve this scope statement.                                                              | S      |
| 7.2 Curriculum independence  | PASS   | NSW routes and syllabus materials function as analytical and pedagogical overlays rather than constituting the entire map.                         | DESCRIPTION / REPO              | Preserve the distinction.                                                                   | S      |
| 7.3 Gender representation    | QUERY  | A women composers lens is present, but its existence alone cannot establish adequate integration of women's musical contributions.                 | DESCRIPTION / REPO              | Audit representation within ordinary cards and core repertoire, not just lens membership.   | M      |
| 7.4 Cultural protocols       | PASS   | The card renderer supports deceased-person notices, cultural protocols and artists' own voices. These provisions already exist.                    | REPO — card.js, lines 301–304   | Retain and verify their content and application.                                            | S      |
| 7.5 Regional representation  | QUERY  | The Americas and Australia lens assists exploration beyond Europe, but geographical adequacy has not been established.                             | DESCRIPTION                     | Conduct a representative repertoire audit. Do not introduce geographical quotas.            | M      |
| 7.6 Reading accessibility    | QUERY  | Three learning levels and interactive definitions provide useful support. Reading complexity across the ordinary cards remains untested.           | DESCRIPTION / REPO              | Sample comprehension with younger learners and students learning English.                   | M      |
| 7.7 Language                 | QUERY  | The interface is English-language. This limits international accessibility but does not justify immediate machine translation of the whole Garden. | REPO                            | Prioritise clear English; investigate translations only with sufficient editorial capacity. | L      |
| 7.8 Economic accessibility   | PASS   | The free, non-commercial model and browser-based delivery reduce financial barriers.                                                               | DESCRIPTION                     | Preserve open access.                                                                       | S      |
| 7.9 Technical accessibility  | QUERY  | External recording platforms, bandwidth requirements and third-party restrictions may limit access internationally.                                | DESCRIPTION / REPO              | Test representative low-bandwidth and restricted-access environments.                       | M      |
| 7.10 Cultural accountability | QUERY  | The site provides a route for reporting cultural concerns. This does not demonstrate specialist or community review of every relevant item.        | REPO — card.js, line 426        | Retain existing provisions and establish proportionate review procedures.                   | M      |

The outstanding Encounters review addresses the more specific questions of intercultural transmission, representation and attribution. I have deliberately not duplicated that review here.

## **8. Sustainability and quality assurance**

The Garden has a substantial maintenance burden. A single teacher can reasonably curate it, but only if the technical infrastructure reduces the amount of repetitive verification work.

| Area                          | Status | Finding                                                                                                                                                                                                                                                              | Based on                                                                                                                            | Suggested change                                                                      | Effort |
| ----------------------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------ |
| 8.1 Version control           | PASS   | Locked baselines and documented restoration procedures provide protection against destructive changes.                                                                                                                                                               | REPO — [LOCK.md](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/LOCK.md?utm_source=chatgpt.com)                   | Retain.                                                                               | S      |
| 8.2 Build architecture        | PASS   | The separation of data, map construction, card rendering and template generation is appropriate for a project of this scale.                                                                                                                                         | REPO — README and source structure                                                                                                  | Retain modularity.                                                                    | S      |
| 8.3 Layout validation         | PASS   | Build-time label collision checking already exists.                                                                                                                                                                                                                  | REPO — build.py                                                                                                                     | Extend only where real layout defects are identified.                                 | S      |
| 8.4 Regression testing        | PASS   | The regression runner contains fifteen default test suites and fails the overall run when a suite does not satisfy its completion conditions.                                                                                                                        | REPO — [dev/run_tests.sh](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/dev/run_tests.sh?utm_source=chatgpt.com) | Retain. No independent claim is made that the tests currently pass.                   | S      |
| 8.5 Test assertion quality    | FAIL   | The inspected `f6test.py` exercises deep links, keyboard tracing, mobile taps, pinching and touch tracing, but many expected states are printed rather than asserted. A wrong interaction result could therefore escape detection without producing a browser error. | REPO — [f6test.py](https://github.com/shmungfroi/thegardenofearthlysounds/blob/main/dev/tests/f6test.py?utm_source=chatgpt.com)     | Convert expected behavioural outcomes into explicit assertions.                       | M      |
| 8.6 Device coverage           | QUERY  | Mobile testing already exists in Chromium with a 390×844 viewport and simulated touch. This does not verify real Safari or iPad behaviour.                                                                                                                           | REPO — f6test.py                                                                                                                    | Extend existing testing to Safari/WebKit and physical devices.                        | M      |
| 8.7 Recording maintenance     | QUERY  | The repertoire contains a large number of external media links. The renderer already handles missing reliable recordings, but ongoing verification coverage is not established.                                                                                      | REPO — card.js, lines 330–337                                                                                                       | Establish periodic link checking with separate musical-identity verification.         | M      |
| 8.8 Source traceability       | QUERY  | The card supports a Sources section. Whether individual historical claims and relationship reasons are sufficiently supported requires content sampling.                                                                                                             | REPO — card.js, lines 422–423                                                                                                       | Audit claim-to-source traceability rather than merely checking source-field presence. | M      |
| 8.9 Contribution mechanism    | PASS   | Direct email contact is adequate for the present stage. A large community contribution platform would create unnecessary administration.                                                                                                                             | DESCRIPTION / REPO                                                                                                                  | Retain direct contact.                                                                | S      |
| 8.10 Correction reporting     | PASS   | The Guide provides version information for reporting problems. This is already a useful provision.                                                                                                                                                                   | REPO — template.html, lines 1410–1411                                                                                               | Retain.                                                                               | S      |
| 8.11 Independent review queue | PASS   | The repository-based queue separates development, independent assessment, reconciliation and human approval.                                                                                                                                                         | REPO — REVIEWS.md                                                                                                                   | Continue the existing process.                                                        | S      |
| 8.12 Educational validation   | QUERY  | The inspected technical tests concern software behaviour. Independent evidence of learning outcomes has not been supplied.                                                                                                                                           | REPO / DESCRIPTION                                                                                                                  | Establish a small, repeatable educational usability trial.                            | M      |

## **9. Top five changes, ranked by impact**

# **01**

**Make listening the first meaningful musical action.**

The Garden already contains recordings, core works and listening activities. The problem is their position in the interaction hierarchy. Elevate the existing material rather than building another feature.

Impact: educational efficacy · Effort: M · Finding 5.1

# **02**

**Correct the communication of historical time.**

Make the non-linear scale and the lantern dating convention transparent. Preserve the visual composition unless testing demonstrates that a larger architectural change is necessary.

Impact: intellectual integrity · Effort: S–M · Findings 6.1–6.2

# **03**

**Improve mobile legibility and equitable interaction.**

Address tiny navigation text, colour-dependent meanings, global keyboard interception and inaccessible trail removal. These are grounded in the source, not speculative design preferences.

Impact: accessibility and visual quality · Effort: M · Findings 1.5, 4.3–4.5, 4.8

# **04**

**Test the Nursery as the natural entry point for learning.**

Do not immediately add a new interface or navigation system. Establish whether the existing Nursery and Journeys provide enough direction for a newcomer.

Impact: independent learning · Effort: S–M · Findings 5.5–5.7

# **05**

**Strengthen verification rather than expanding functionality.**

Turn observational tests into explicit assertions, conduct representative historical audits and test the Garden with real learners.

Impact: reliability and sustainability · Effort: M · Findings 8.5–8.12

## **10. Proposed educational efficacy trial**

This is a review recommendation, not a new development specification.

| Task                                                            | What it tests                        |
| --------------------------------------------------------------- | ------------------------------------ |
| Find and listen to an unfamiliar work without instruction.      | Initial discoverability              |
| Explain the relationship between two connected lanterns.        | Symbolic comprehension               |
| Identify an audible musical characteristic shared by two works. | Comparative listening                |
| Explain how that characteristic changed.                        | Historical and musical understanding |
| Create and share a short journey.                               | Independent learning and authorship  |
| Explain a newly discovered term in one's own words.             | Conceptual understanding             |

Run the same trial with a younger student, senior student, teacher and adult unfamiliar with the Garden. Record where they hesitate, misunderstand or require assistance.

The purpose is not to demonstrate that the Garden works. It is to discover where it does not.

## **11. What I could not check**

| Component                                 | Verification status                  |
| ----------------------------------------- | ------------------------------------ |
| Review queue, brief and log               | Verified                             |
| Repository version                        | Verified                             |
| Map construction and chronology           | Source inspected                     |
| Card rendering and listening order        | Source inspected                     |
| Navigation and interaction implementation | Source inspected                     |
| Regression test architecture              | Source inspected; tests not executed |
| Live website                              | Inaccessible during this review      |
| Desktop visual appearance                 | Not verified                         |
| Phone and iPad experience                 | Not verified                         |
| Screenshots                               | Not supplied                         |
| Screen-reader behaviour                   | Not independently tested             |
| All recordings and scores                 | Not individually verified            |
| Complete historical dataset               | Not audited                          |
| Actual student learning outcomes          | Not independently measured           |

For a subsequent visual review, the six screenshots already identified by Claude in the brief are appropriate. I do not need another specification written for that purpose.

## **12. Overall verdict**

## **Independent assessment**

| Originality and identity          | Strong foundation                |
| --------------------------------- | -------------------------------- |
| Rendered beauty                   | Unverified                       |
| Functional architecture           | Strong, with specific defects    |
| Educational architecture          | Strong potential                 |
| Demonstrated educational efficacy | Unverified                       |
| Historical model                  | Corrections required             |
| Accessibility                     | Improvements required            |
| Sustainability                    | Credible, with maintenance risks |

**The Garden should now enter a period of consolidation rather than substantial feature expansion.**

Its defining achievement is not the quantity of repertoire or the number of interactive mechanisms. It is the attempt to make musical history intelligible through relationships, listening and exploration.

That is a worthwhile educational proposition.

The principal risk is that the development of the Garden becomes more intellectually interesting to its creators than the experience of using it is to its learners. An increasingly sophisticated map is not necessarily an increasingly effective teacher.

Do not simplify the underlying music. Simplify access to its richness.

I recommend preserving the architectural identity, correcting the verified deficiencies, and establishing how effectively real people learn through the existing Garden before introducing another major system.

No plan, source file, website or review queue has been modified. All suggested changes remain subject to Claude's reconciliation and your approval.

**Save as:**

`dev/tests/reports/spec-garden-review/REVIEW-1-chatgpt.md`