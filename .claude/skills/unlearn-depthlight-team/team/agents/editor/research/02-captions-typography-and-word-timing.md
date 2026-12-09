# 02 - Captions, on-screen text, typography and word timing

Research file for the Editor. Format assumed throughout: vertical 1080x1920, 70 to 95 seconds, one narrator at 2.6 to 3 words per second (156 to 180 words per minute), picture change about every 1.6 s, every spoken word burned in as a caption (small white capitals, thin dark outline, centred near 69% of frame height = about y 1325 px, words arriving one at a time and building to two short lines, key words red or enlarged). Captions are drawn in Python from speech-recognition word timings.

How to read the tags at the end of each rule:

- (official standard) = a published standard, style guide or regulation.
- (study) = peer-reviewed or pre-print research. "via search summary" means I saw only a search-engine summary of the paper, not the paper.
- (named practitioner) = a named person, named creator breakdown, or the documentation of a named tool.
- (common practice) = vendor blogs and tutorials; many have something to sell, so treat numbers as starting points.
- (my own derivation) = my arithmetic or reasoning from the sources. Test before trusting.

Pixel numbers are for a 1080x1920 frame. Frame counts assume 30 fps unless stated (1 frame = 33 ms).

---

## Table A - the standards side by side

| Item | Netflix (English Timed Text Style Guide + Timing Guidelines) | BBC Subtitle Guidelines (read only through two secondary summaries: Clevercast, UCOP) | DCMP Captioning Key | FCC 47 CFR 79.1(j)(2) | WCAG 2.1 | TED subtitling tips |
|---|---|---|---|---|---|---|
| Characters per line | 42 | No character count; line at most 68% of frame width (16:9), 90% (4:3) | 32 (figure quoted from DCMP by Glasser et al. 2021; the DCMP "Text" page as fetched did not show it) | none | none | 42 |
| Lines | 2 max | 2 recommended, 3 only if nothing important is hidden | 2 preferred, 3-4 occasionally | none | none | 2 max |
| Reading speed | 20 characters/s adult, 17 characters/s children (words per minute was removed in 2018) | 160-180 words/min = 0.33-0.375 s per word | "optimally" no more than 130 (lower), 140 (middle), 160 (upper level) words/min | none | none | 21 characters/s max |
| Minimum duration | 20 frames at 24 fps (written as 5/6 s on one page and 4/5 s on another) | about 0.3 s per word (4 words = 1.2 s) | 40 frames = 1 s 10 frames = 1.33 s | none | none | not given |
| Maximum duration | 7 s | not given in the summaries | 6 s | none | none | not given |
| Gap between captions | 2 frames minimum; gaps of 3-11 frames (24 fps) must be closed to 2; otherwise half a second or more | avoid gaps under 1-1.5 s; if unavoidable, hold the earlier caption until the next starts | not given | none | none | not given |
| Sync to audio | in-time on the first frame of audio, 1-2 frames off is acceptable; out-time ideally at least 0.5 s after audio ends if nothing follows | timing beats a pretty line break; no numeric tolerance in the summaries | "at approximately the same time"; may borrow 15 frames before or after the audio before editing words | "coincide ... to the greatest extent possible" | captions must be synchronised (no number) | not given |
| Line breaks | break after punctuation, before conjunctions/prepositions; bottom-heavy pyramid; list of pairs never to split | break at full stop, comma or dash where possible | break where speech pauses; list of pairs never to split | none | none | lines near equal length, keep "linguistic wholes" |
| Case | mixed (sentence) case | mixed; capitals only sparingly for stress | mixed preferred; capitals only for shouting | none | none | not given |
| Font | Arial as placeholder for a proportional sans serif, white | system sans (Helvetica on iOS, Roboto on Android) | white, medium weight, proportional sans serif, drop or rim shadow, translucent box on light pictures | none | large text = 18 pt, or 14 pt bold | not given |
| Contrast | not given | not given | shadow plus box | "viewable" | 4.5:1 normal text, 3:1 large text (AA); 7:1 / 4.5:1 (AAA) | not given |
| Position | centred, top or bottom | central 90% vertically and 75% horizontally (16:9) | bottom two lines; move if it covers faces, mouths or graphics; must not jump around | must "not block other important visual content" | not given | not given |
| Numbers | one to ten in words, 11 and up in digits; ages always digits; spell out a number that starts a sentence | not in the summaries | one to ten in words, digits above ten; percent sign with digits | must match the spoken words | n/a | n/a |
| Flashing / motion | n/a | n/a | n/a | n/a | no more than 3 flashes in any 1 s; moving content over 5 s should be pausable | n/a |

Important: every one of these was written for television or film subtitles shown as whole phrases, not for burned-in word-by-word Shorts captions. Use them as the outer limits of readability, not as a recipe.

---

## 1. How much text, how fast

1. Treat 2.6-3 words per second as already at the top of every standard's comfort range: the BBC target is 160-180 words per minute and DCMP's "upper level" optimum is 160. Do not let the narration be sped up further in the edit. (official standard)
2. Check characters per second on every caption block, not only words: Netflix allows up to 20 characters per second for adults and 17 for children, TED 21. A block of long words can break the limit even when the word count looks fine. (official standard)
3. At 3 words per second English narration runs at roughly 16-17 characters per second including spaces, so the format sits under Netflix's adult limit but right at its children's limit. If a video is aimed at young viewers, slow the read or shorten the lines. (my own derivation)
4. Give each caption block at least 0.3 s for every word in it (BBC), and never less than 0.83 s in total (Netflix's 20 frames at 24 fps). A two-word block that flashes for 0.4 s is unreadable even though each word "had its time". (official standard)
5. Prefer DCMP's stricter 1.33 s minimum whenever the pictures are busy, because viewers also have to look at the drawing. (official standard)
6. Never keep one block on screen longer than 6-7 s (DCMP 6 s, Netflix 7 s). In this format a block that lasts more than about 2.5 s means too many words were packed into it. (official standard)
7. Do not edit the words to slow the captions down. The FCC requires captions to match the spoken words, and DCMP only allows editing as a last resort after borrowing time. In a short with a fixed voice track, fix pace by re-chunking, not by rewriting. (official standard)
8. Expect viewers to cope with this speed: in an eye-tracking study, comprehension was not harmed at 20 characters per second compared with 12, for young educated viewers. (study: Szarkowska and Gerber-Moron 2018)
9. Expect viewers to spend about 40-60% of each caption's on-screen time reading it, and the rest on the picture; faster captions raise that share. The picture therefore gets roughly half the attention at best. (study: Szarkowska and Gerber-Moron 2018)
10. Do not hold slow, sparse captions "to be safe": at 12 characters per second viewers re-read about two in three captions, at 20 characters per second about one in five. Lingering text pulls the eye back off the picture. (study: Szarkowska and Gerber-Moron 2018)
11. Budget the whole video: 80 s at 2.8 words per second is about 224 words and, at 5-6 words per block, about 40-45 caption blocks. If the block count is far from that, the chunking is off. (my own derivation)
12. Remember all research speeds above come from young, fluent adult readers. Children, second-language viewers and older viewers read slower, and DCMP sets 130-140 words per minute for lower levels. (official standard)

## 2. Lines, line length and where to break

13. Use at most two lines per caption block. Every standard read (Netflix, BBC, DCMP, TED) sets two as the normal maximum. (official standard)
14. Keep each line much shorter than the 32-42 characters television allows; those numbers assume a wide screen. For a centred caption in a vertical frame, stay near 15-20 characters per line. (common practice: Submagic's Premiere recipe uses 15 characters maximum per line; my own derivation for the range)
15. Set the real limit in pixels, not characters: no caption line wider than about 700 px if you want to clear Google's official right-hand danger column, and never wider than 840 px. Measure with the real font; capitals in a bold face are wide. (my own derivation from Table C safe zones)
16. Put 2 to 4 words on a line and 3 to 7 words in a block. Vendor guides for the "Hormozi" look say 2-4 words visible at a time, and 4-6 words for a two-line block. (common practice: Submagic, Kapwing)
17. Break lines where the voice pauses. DCMP's rule is to break "at logical points where speech normally pauses"; with word timings you can see the pauses directly. (official standard)
18. Start a new block at every sentence end, and at any silence of 0.5 s or more. stable-ts's default regrouping splits on sentence punctuation and on gaps of 0.5 s for the same reason. (named practitioner: stable-ts documentation)
19. Never split an article from its noun ("THE / KING"). (official standard: Netflix, DCMP)
20. Never split an adjective from its noun ("ROMAN / ARMY") when both fit on a line. (official standard: Netflix, DCMP)
21. Never split a first name from a last name, or a title from a name ("QUEEN / ELIZABETH"). (official standard: Netflix, DCMP)
22. Never split a preposition from its phrase ("IN / 1066"); break before the preposition instead. (official standard: Netflix says break before prepositions; DCMP says do not break a prepositional phrase)
23. Never end a line on a conjunction (and, but, or); put the conjunction at the start of the next line. (official standard: DCMP)
24. Never split an auxiliary or a negation from its verb ("DID / NOT GO", "HAD / BEEN"). (official standard: Netflix, DCMP)
25. Never split a verb from its subject pronoun ("HE / RAN"). (official standard: Netflix)
26. Never split a number from its unit or its noun ("300 / SHIPS", "40 / YEARS"). (my own derivation, extending the modifier rule)
27. Do not end one sentence and start another on the same line unless both are one or two words. (official standard: DCMP)
28. When two lines are unequal, Netflix asks for a bottom-heavy pyramid (shorter line on top) while TED asks for lines as equal as possible. For a block that builds word by word, equal lines are safer because the block's width changes less as it fills. (official standard for both positions; my own derivation for the choice)
29. Avoid a single orphan word on either line. Netflix warns against one or two words alone on the top line. (official standard)
30. When a good line break and good timing conflict, timing wins. That is the BBC's stated priority. (official standard, via Clevercast summary)
31. Decide the whole block's two lines before the first word appears, and place every word at its final position from the start. If words re-flow as the line grows, the reader loses their place. (my own derivation)
32. Because of rule 31, compute the block's final width first and keep the block's centre fixed; do not re-centre after each new word unless the reference look clearly does so. Check the reference frame by frame and copy what it does. (my own derivation)
33. Keep to one idea per block; if a block holds two ideas, split it. (common practice: Cursa course)

## 3. Duration, gaps and synchronisation

34. Show each word on the first frame in which it is heard. Netflix's rule is in-time on the first frame of audio with only 1-2 frames (42-83 ms at 24 fps) of tolerance. (official standard)
35. If you must be off, be early, not late. Lip-sync research found people detect sound arriving 45 ms before the picture but tolerate sound arriving up to 125 ms after it; a caption that appears slightly before its word is the tolerated direction. (official standard: ITU-R BT.1359, read through a tutorial; applying it to captions is my own derivation)
36. Aim for each word to appear between 0 and 2 frames (0-66 ms) before its spoken start, and treat anything later than 45 ms after the start as a visible error. (my own derivation from BT.1359 and Netflix)
37. For names and numbers, lead by a few frames more so the eye is on the word when it is said. (common practice: Cursa course)
38. Know your tool's bias before applying a lead: one benchmark found Whisper's own word times run about 150 ms early, while several commercial services run over 50 ms late, and wav2vec2-style aligners tend to start words late. Measure, then add a single global offset. (study: FA-Bench pre-print 2026; "Where Words Begin and End" pre-print 2026, abstracts only)
39. Never add a lead on top of raw Whisper times without checking: 150 ms early plus a 66 ms lead puts the word 6 frames ahead of the voice, which is past the 125 ms detection threshold. (my own derivation)
40. Hold the last block of a sentence for up to half a second after the voice stops when nothing follows. Netflix asks for out-time at least 0.5 s after the audio ends. (official standard)
41. Do not leave short blank gaps between blocks in continuous speech. Netflix closes any gap under half a second to 2 frames; the BBC says to hold the earlier caption until the next begins if the gap would be under about 1-1.5 s. (official standard)
42. In practice: when the narrator is still talking, the old block disappears on the same frame the new block's first word appears. A blank frame or two between them reads as a flicker. (my own derivation from rule 41)
43. Clear the screen in real pauses of a second or more, so a stale caption is not sitting over a new picture. (my own derivation)
44. Where a block ends within a few frames of a picture cut, move the block change onto the cut. Netflix snaps subtitles to a shot change when they fall within half a second of it. (official standard)
45. With a picture change every 1.6 s and blocks of about 2 s, many blocks will straddle a cut; that is allowed, but do not let a block begin 1-3 frames before or after a cut. Snap it. (official standard: Netflix shot-change rules; my own derivation for the threshold)
46. DCMP's "borrow 15 frames" (half a second before or after the audio) was written for whole-phrase captions that need reading time. It does not license word-by-word captions to drift half a second. (official standard; my own derivation for the limit)
47. Keep timing behaviour the same all video long. The BBC asks for caption timing to be as consistent as possible. (official standard, via Clevercast summary)

## 4. Dynamic caption styles: what exists and what the evidence says

48. Know the five styles by name: (a) one word at a time in one spot (RSVP); (b) 2-4 word chunks that swap; (c) a full phrase shown at once with the spoken word highlighted (karaoke); (d) words popping in one by one and building a line (the reference look); (e) full static sentences. (common practice: Kapwing, BlitzCut)
49. The "Hormozi style" as described by tool vendors: 2-4 words at a time, all capitals, heavy sans serif (The Bold Font or Montserrat Black in the older videos, Anton in newer ones), white with the active or key word in yellow, sometimes green or red accents, shadow or outline, sometimes emoji. None of this comes from Hormozi or his editors directly. (named practitioner, second-hand: Submagic, Kapwing and others)
50. The "MrBeast style" as described by vendors: Komika Axis (one vendor says CCSignLanguage), capitals, black stroke, key words coloured. Also second-hand. (named practitioner, second-hand: Submagic and font blogs)
51. Do not repeat retention numbers for dynamic captions as fact. No source I found has a controlled test that isolates caption style; one vendor article says so about itself in plain words. (common practice: BlitzCut admits no controlled test)
52. The solid evidence is only for captions versus no captions: an internal Facebook figure of 12% more view time, a Verizon/Publicis survey (5,616 US adults, 2019) reported as 80% "more likely to finish" with captions and 69% watching muted in public, and one independent A/B test that found only about 5% more view time. All reached me through vendor write-ups. (study, second-hand via 3Play Media and Kapwing)
53. Do not use pure one-word-at-a-time captions for this narration speed. In a study with deaf and hard-of-hearing students, every participant rated one-word captions "too difficult" (1 or 2 out of 5) at 180 words per minute, and they were significantly less comfortable than 6- or 12-word lines at 140, 180 and 240. (study: Glasser et al. 2021, 14 participants)
54. The stated reason is split attention: with one flashing word the viewer cannot glance at the picture without missing words. A history cartoon needs those glances. (study: Glasser et al. 2021)
55. The building-line style avoids the worst of this because earlier words stay on screen, so a viewer who looked at the picture can catch up. Keep that property: never erase a word before its block ends. (my own derivation from rules 53-54)
56. The same study's authors suggest one-word display may suit very short texts where there is no picture to watch. Reserve single giant words for a one-beat punch (a name, a date, "WRONG"), not for sentences. (study: Glasser et al. 2021)
57. Word-by-word reveal should be limited to short lines of about 3-7 words. (common practice: Cursa course)
58. Accessibility writers criticise word-timed captions because the viewer can never read ahead, phrase boundaries are broken, constant motion can cause dizziness or nausea in people with vestibular disorders, and burned-in text cannot be resized or switched off. Take the criticism seriously: keep motion small and phrases whole. (named practitioner: Disabled World explainer)
59. Because burned-in captions cannot be turned off or read by a screen reader, also upload a normal caption file (SRT) with each video. W3C says automatic captions do not meet requirements unless confirmed fully accurate. (official standard: W3C WAI)
60. Moving text that runs longer than 5 seconds with no way to pause is a WCAG concern (success criterion 2.2.2). You cannot add a pause button inside a Short, so the practical answer is restraint: small, brief motion only. (official standard; my own derivation for the answer)
61. Never let a highlight strobe. WCAG's limit is 3 flashes in any one second, and saturated red flashes are a named hazard. At 3 words per second a full-word red on/off highlight is right at that rate; it is safe only because captions are small, so never do it to large text or to the whole frame. (official standard: WCAG 2.3.1; my own derivation for the application)
62. Kapwing recommends sentence case for social captions while every "viral style" breakdown uses all capitals. The reference channel uses capitals; follow the reference, and compensate with the spacing rules in section 7. (common practice: sources disagree)

## 5. What reading research says about fast captions

63. People can read single words shown in one spot at about 4 words per second with performance similar to normal text, in tasks with nothing else to look at. Our 3 words per second is below that, which is why building captions are readable at all. (study: Proaps and Bliss 2014, as cited by Glasser et al.)
64. The ceiling for understanding is near 300 words per minute for both reading and listening, so 180 words per minute leaves a margin, but not a large one once the viewer must also watch pictures. (study: Primativo et al. 2016, via search summary only)
65. In normal reading people jump back to re-read about 10-15% of the time, and when re-reading is blocked comprehension drops, for easy and hard sentences alike. Captions that erase words as they go block re-reading; captions that keep the phrase visible allow it. (study: Schotter, Tran and Rayner 2014, via university press release)
66. Showing on-screen text identical to the narration, alongside pictures and at a pace the viewer cannot control, often reduces learning compared with narration and pictures alone (the redundancy effect); results across 63 studies are mixed. (study: Frontiers in Psychology review 2023)
67. Short keywords on screen help more reliably than full identical text, especially for complex content. This supports making the key word stand out and keeping the running caption small and quiet. (study: Frontiers review 2023; my own derivation for the design consequence)
68. Spoken-plus-written beats spoken-only when speech is fast or fleeting, because text compensates for words that vanish. That is the honest case for captions on a 3-words-per-second narrator. (study: Adesope and Nesbit 2012, via search summary only)
69. Because many viewers watch muted, captions are the narration for them; the redundancy cost only applies to viewers with sound on. Serve both by keeping captions complete but visually modest. (my own derivation from rules 52 and 66-68)
70. If the ratio of text to display time stays constant, reading speed stays constant: viewers adapt how they share time between text and picture. Keep the density steady across the video so they can settle into a rhythm. (study: Luyken 1991 as cited by Glasser et al.)

## 6. Typeface

### Table B - caption fonts, licence and where they are used

| Font | Style | Licence (as found) | Where used / who recommends | Note |
|---|---|---|---|---|
| Montserrat (Bold 700 to Black 900) | geometric sans, wide | SIL Open Font License 1.1 (confirmed on the project's GitHub) | named by vendors as the Shorts/Reels/TikTok default and as a Hormozi font; Remotion's caption template uses Montserrat 700 | variable font exists; thin weights are not usable for captions |
| Poppins (9 weights, Thin to Black) | geometric sans | repository ships an OFL.txt file (licence name not printed on the page I read) | common short-form caption font | by Indian Type Foundry |
| The Bold Font | heavy sans, capitals only in the free version | DaFont lists it "100% Free"; a paid PRO version with lowercase exists; exact commercial terms not shown on the page | vendors say Hormozi's older captions | check the author's own terms before commercial use |
| Anton | condensed heavy sans | distributed by Google Fonts; I could not open the licence page (believed OFL - verify) | vendors say Hormozi's newer captions | condensed: see rule 76 |
| Komika Axis | comic capitals | DaFont lists it "Free for personal use"; other blogs claim commercial use is free - sources disagree | vendors say MrBeast subtitles | do not use commercially until the licence is confirmed |
| Bangers | comic display | in Google Fonts' "ofl" folder with OFL.txt (SIL OFL) | comic-style captions and titles | safe free alternative to Komika Axis |
| Bebas Neue | condensed capitals | not checked in this research (believed OFL - verify) | titles and hook text | condensed |
| Proxima Nova | humanist-geometric sans | paid; from US$39.99 per style; the desktop licence text I read lists static assets and print and does not mention video | brand and creator work | ask the foundry before using in video |
| Arial Black, Impact, Arial | system fonts | supplied with Windows; Microsoft's FAQ says captions and text in videos are allowed if rendered as a picture and the font file is not embedded; the files may not be copied or redistributed | Arial is Netflix's placeholder face; Impact is the classic meme face | fine on the build machine, do not commit the font files to a shared repository |
| Helvetica / Roboto | system sans | system fonts | BBC guidance (via summary) prefers the platform's own sans | for closed captions, not burned-in display text |
| Atkinson Hyperlegible, Open Sans, Lato, Noto Sans, Source Sans | text sans | not checked here | Kapwing's list of readable subtitle faces | choose bold weights |

71. Use one type family for all captions in a video and across the channel. DCMP requires a consistent font throughout; Cursa says one sans family in two weights. (official standard; common practice)
72. Choose a proportional sans serif. DCMP and Netflix both specify one. (official standard)
73. Use a bold to black weight for white-on-picture captions; thin and light weights disappear without a box. (common practice: Kapwing; BlitzCut ranks 700 "recommended" and 900 "excellent")
74. DCMP asks for medium weight because it assumes a box behind the text. Without a box, heavier is right. (official standard versus common practice - a real disagreement explained by the missing box)
75. Prefer a font with a licence you can prove. Montserrat, Poppins and Bangers are open (SIL OFL family); Komika Axis and The Bold Font have unclear commercial terms; Proxima Nova is paid. (named practitioner: licence pages listed in Table B)
76. Avoid condensed faces for the running captions: in a glance-reading study condensed type took 11.2% longer to read than regular width. Anton, Bebas Neue and Impact are condensed; keep them for big titles. (study: MIT AgeLab 2017, reported by Nielsen Norman Group)
77. This conflicts with the newer "Hormozi" look (Anton). Condensed type fits more letters at a bigger size, which is the trade creators are making; for small captions the regular width is the evidence-backed choice. (my own derivation; sources disagree)
78. Pick a face whose capitals have open, distinct shapes, and check the hard pairs at caption size on a phone: I and L, O and D and 0, C and G, 5 and S, 8 and B. (common practice: Kapwing recommends faces with distinct letter shapes)
79. For captions in capitals, x-height does not matter; cap height does. Guides that praise "tall x-height" are talking about lowercase text. (my own derivation)
80. Keep the font files inside the project and load them by path, so a render on another machine cannot silently fall back to a default font. Pillow, for one, falls back to a basic font when FreeType or the file is missing. (named practitioner: Pillow documentation; my own derivation)

## 7. Case, size, spacing

81. All capitals are slower to read than mixed case in long passages, which is why DCMP, the BBC and Netflix all use mixed case and reserve capitals for shouting. (official standard)
82. For single words and short labels read at a glance, capitals win: lowercase took 26% longer than uppercase in the MIT glance-reading study, and the lowercase penalty was worse at small sizes. (study: MIT AgeLab 2017)
83. Uppercase is more legible than mixed case at very small sizes, with the advantage disappearing at larger sizes. Small captions in capitals are therefore defensible. (study: Arditi and Cho 2007, via search summary only)
84. Capitals are acceptable for text that fits on less than one line. Two short caption lines of 2-4 words each stay inside that advice; paragraphs in capitals do not. (named practitioner: Matthew Butterick, Practical Typography)
85. Always add letter spacing to capitals: 5-12% of the font size. At 60 px that is 3-7 px extra between letters. Capitals are drawn to sit beside lowercase and look cramped against each other, most of all at small sizes. (named practitioner: Butterick)
86. Start at about 6% tracking and never open the spacing so far that another letter would fit in the gap. (named practitioner: Butterick, the range; my own derivation for the starting value)
87. Keep kerning switched on when you track capitals; tracking is added on top of kerning, not instead of it. (named practitioner: Butterick)
88. Check the worst kerning pairs in capitals by eye at final size: AV, AW, AY, TA, LT, LY, PA, FA, TO. A gap in "WAY" or "TAX" reads as a word break at this size. (my own derivation)
89. Because all capitals mark shouting in the subtitle standards, you have lost capitals as an emphasis tool. Emphasis must come from colour or size (section 9). (official standard: DCMP, BBC; my own derivation for the consequence)
90. Vendor guidance for 1080x1920 puts caption font size at 60-75 px, with 48-55 px as the readable minimum and 100 px as the point where text starts blocking the picture. (common practice: BlitzCut)
91. Another tool scales captions to 6.5% of video height, and Remotion's template uses 80 px Montserrat Bold. A different BlitzCut page says captions are 7-10% of frame height. These disagree by a factor of two because "font size" is not letter height. (common practice: sources disagree)
92. Always reason in cap height, not font size: a 60 px Montserrat-like bold face has capitals roughly 42 px tall. Measure your font's real cap height once and write it down. (my own derivation; BlitzCut also warns font-size px is not letter height)
93. Minimum by visual angle: legibility guidance asks for characters 20-22 minutes of arc tall (16-18 can be acceptable). On a phone about 68 mm wide held at 35 cm, 20 minutes of arc is about 2.0 mm, which is about 32 px of cap height, which is a font size of about 46 px. That agrees with the vendors' 48 px floor. (study, via search summary, for the angle; my own derivation for the pixels - the phone width and distance are assumptions)
94. Fluent reading speed stops improving once letters reach about 0.2-0.25 degrees; above that, bigger is not faster. So a "small" caption that clears rule 93 loses nothing in reading speed and gives the picture more room. (study: Legge and Bigelow 2011, via search summary only)
95. Working recommendation for the reference look: 52-64 px font size for the running caption (cap height about 36-45 px), never under 48 px. Confirm against a measured reference frame. (my own derivation)
96. WCAG counts text as "large" from 18 pt, or 14 pt bold (about 24 px and 18.5 px in web terms). Bold captions at 50 px and up are large text, so the 3:1 contrast minimum applies - but aim higher (section 8). (official standard)
97. Run the arm's-length test on a real phone: if you have to concentrate to read, add 10 px; if the text hides too much picture, remove 5-10 px. (common practice: BlitzCut)
98. Keep the whole two-line block between about 130 and 200 px tall including line gap; BlitzCut's ceiling for any caption block is 200-350 px (10-18% of frame height). (common practice for the ceiling; my own derivation for the target)
99. Set line spacing (baseline to baseline) at about 1.15-1.3 times the font size for capitals. Capitals have no descenders, so the 1.5 used in Remotion's template leaves a wide gap that splits the block in two. (named practitioner: Remotion uses 1.5; my own derivation for the tighter value)
100. Keep the same font size for every ordinary word in the video. Remotion's template shrinks the font to fit long pages; do not copy that - re-chunk the words instead, because size should mean emphasis only. (my own derivation, against a named tool's default)

## 8. Outline, shadow, box and contrast

101. Text needs its own contrast against whatever is behind it; a cartoon background changes every 1.6 s, so the caption must carry its own dark edge. (common practice)
102. Practitioner ranking for readability over changing pictures: solid or semi-opaque box first, outline second, drop shadow alone last. (common practice: BlitzCut; W3C mailing-list discussion with Christian Vogler of Gallaudet saying outlines help but a background is more readable)
103. No controlled study comparing outline, shadow and box for subtitles turned up; one eye-tracking thesis found a drop shadow improved legibility of on-screen text. The ranking in rule 102 is opinion. (study, via search summary: TU Delft)
104. The reference uses a thin outline, not a box. Keep the outline, and add a soft dark shadow or glow behind it for bright pictures; DCMP itself specifies a drop or rim shadow. (official standard for the shadow; my own derivation for combining)
105. Outline width: one vendor says 3-4 px on caption-size text is reliable and 1-2 px is not. On a 60 px font that is 5-7% of the font size. (common practice: BlitzCut)
106. Remotion's template uses a stroke of font size divided by 7, painted behind the fill, so the visible outer edge is about font size divided by 14 = 7%. Two independent sources land on 5-7%. (named practitioner: Remotion; my own derivation for the visible half)
107. Working rule: visible outline = 5-7% of font size, so 3-4 px at 56-60 px. "Thin" in the reference means the low end; do not go under 3 px at 1080 wide or it vanishes after the platforms recompress the video. (my own derivation)
108. Draw the outline behind the fill, never over it. A stroke drawn on top eats the inside of the letters and makes a bold face look thin. (named practitioner: Remotion's "stroke then fill" paint order)
109. Use round joins on the outline. A mitred join makes spikes at sharp corners of A, M, N, V and W. (my own derivation; Skia's default join is mitre, so it must be changed deliberately)
110. Outline colour: near-black, not pure black over a dark scene only if it visibly helps; white on black is the maximum 21:1 contrast. (official standard: WCAG ratio range)
111. A wide outline that fills in a letter's inner shapes counts as background, a narrow one counts as part of the letter, under WCAG's reading. Either way it legitimately raises contrast. (official standard: WCAG 1.4.3 understanding document)
112. White text with a 4 px black stroke averages about 12:1 against typical footage by one vendor's estimate, while a drop shadow alone ranges from 3:1 to 20:1 and often fails 4.5:1 on light pictures. (common practice: BlitzCut, unverified figures)
113. Minimum contrast targets: 4.5:1 for any text, 3:1 for large bold text, 7:1 as the comfortable goal. Check the coloured emphasis words too, not only the white ones. (official standard: WCAG)
114. If you add a shadow, keep it soft and close: a hard offset shadow doubles the letter edges at small sizes. CapCut recipes for this look use a shadow at 100% opacity with heavy blur. (common practice: Submagic's CapCut recipe; my own derivation for the caution)
115. If a particular scene is so bright or busy that outlined white fails, darken the picture behind the caption (a soft dark gradient band) before reaching for a box, to stay inside the reference look. (my own derivation)
116. If a box is ever used, 70-80% black opacity is the usual value. (common practice: BlitzCut, Opus)
117. Use one contrast method all video long. Switching between outline, shadow and box reads as a mistake. (common practice: Cursa)
118. Ask the Artist to keep the caption band of each picture (about y 1230-1420) free of fine detail and of pure white or pure red areas, so the outline has less work to do. (my own derivation)

## 9. Colour and emphasis

119. Default caption colour is white. Every standard and every creator breakdown agrees. (official standard; common practice)
120. Broadcast uses colour to tell speakers apart (the BBC uses white, yellow, cyan and green), while short-form video uses colour for emphasis. With one narrator there is no clash, but never use colour for both jobs in one video. (official standard for BBC colours, from prior knowledge of the BBC guide which I could not open - treat as unverified; my own derivation for the rule)
121. One emphasis colour per video. The reference uses red; keep red and do not add yellow or green on top. (my own derivation; Cursa caps hierarchy at three levels)
122. Common colour meanings in short-form captions: white = normal speech, yellow = key term or answer, red = warning, mistake or danger, green = recommended or good. If a second colour is ever needed, respect these meanings. (common practice: Cursa)
123. Yellow is the most common highlight because it has the highest contrast after white: about 19.6:1 on black against 5.25:1 for pure red. (common practice for the convention; my own calculation for the ratios)
124. Pure red (#FF0000) gives 5.25:1 on black and only 4.0:1 on white. Red words depend on the dark outline far more than white words do, and fail over light pictures without it. (my own calculation with the WCAG formula)
125. WCAG specifically warns that red on dark backgrounds is hard for people with protanopia (a form of red-green colour blindness), who see red as dark; the luminance formula does not capture it. (official standard: WCAG 1.4.3 and 1.4.6 understanding documents)
126. Therefore never signal emphasis by red alone: pair the red with a size increase (or weight) so the emphasis survives for viewers who see red as dim. The reference already uses "red or enlarged"; prefer "red and slightly enlarged". (official standard: WCAG use-of-colour principle, via search summary; my own derivation)
127. Choose a bright, slightly orange-leaning red over a deep crimson; a lighter red keeps more luminance for colour-blind viewers and against the dark outline. Check that the red is still clearly "red" next to red objects in the picture. (my own derivation)
128. Highlight about one word per caption block. One guide says about one key word per caption; others say 1-2 per sentence or 1-3 per beat. (common practice: CapCut, Captions.ai via search summary, Cursa)
129. Highlighting half a sentence destroys the hierarchy; more than about a third of the words in colour means nothing is emphasised. (common practice: CapCut for the first clause; my own derivation for the fraction)
130. Many blocks should have no highlight at all. Emphasis works by being rarer than the default. (named practitioner: Butterick on overused emphasis; my own derivation)
131. Highlight the word that carries the new or surprising information: usually a name, a number or date, a contrast word ("NOT", "ONLY", "NEVER"), or the pay-off of the sentence. No source ranks word classes; this is editorial judgement. (my own derivation; vendors only say "key points, names, calls to action")
132. Prefer the word the narrator stresses with the voice; emphasis that fights the voice's stress feels wrong. (common practice: CapCut says animate emphasis when the keyword is spoken)
133. Highlight the same thing the picture is showing at that moment, so text and drawing point the same way instead of competing. (my own derivation from the redundancy research in rule 67)
134. Do not let emphasis change the meaning: keep qualifiers visible and unshrunk. (common practice: BlitzCut)
135. Size jump for an enlarged key word: 115-130% of the base size. Smaller than 110% reads as an error, and more than about 140% breaks the two-line block. (my own derivation; tutorials show highlight scales from 105% to 150%)
136. When a word is enlarged, lay out the line using its enlarged width from the start, so neighbours do not shift when it grows. (my own derivation)
137. Keep an enlarged word on the common baseline of its line, not vertically centred, or the line appears to wobble. (my own derivation)
138. Do not use emoji in this format. They are a marker of the "Hormozi" look, they add a second picture inside the picture, and they fight the cartoon. (named practitioner, second-hand: Submagic lists emoji as part of that style; my own derivation for the exclusion)
139. Italics are the standards' tool for emphasis and for titles of works; in a bold capital display face italics are weak, so use colour for emphasis and plain capitals for titles. (official standard: Netflix italics rules; my own derivation)

## 10. Placement and platform safe zones

### Table C - platform danger zones at 1080x1920

| Source | Top | Bottom | Left | Right | Safe box |
|---|---|---|---|---|---|
| Google "Universal Video Ad Safe Zones", vertical (official PDF, for YouTube ads) | 288 px | 672 px | 48 px | 192 px | x 48-888, y 288-1248 |
| YouTube Shorts organic (third party: AdaptlyPost) | 120 px | 300 px (360 px with description expanded) | not listed | 96 px | y 120-1620 |
| Instagram Reels organic (third party: AdaptlyPost) | 210 px | 310 px | not listed | 84 px | y 210-1610 |
| Meta Reels ads (third-party reports of Meta's guidance) | 14% = about 270 px | 35% = 672 px (40% with a disclaimer) | 6% = about 65 px | 6% = about 65 px | about y 270-1248 |
| TikTok organic (third party: AdaptlyPost) | 108 px | 320 px | 60 px | 120 px | x 60-960, y 108-1600 |
| TikTok in-feed ad template (third party measurement: ManyPixels) | 240 px | 660 px | 120 px | 120 px, plus a 180 px button column over the bottom 1080 px | about 38% of the frame |
| "Universal" box (third party: AdaptlyPost) | - | - | - | - | 900x1400 px centred = x 90-990, y 260-1660 |
| Conservative working margins (third party: Reap) | about 288 px | 480-672 px | 108-162 px | 108-162 px | - |

140. The reference position, 69% of height = y 1325, is inside every organic safe zone (which end between y 1600 and 1620) and outside the advertising safe zones (which end at y 1248). That is fine for ordinary uploads; if a video is ever boosted as an ad, move captions up to about 60% (y 1150). (official standard: Google PDF; common practice: third-party measurements; my own derivation)
141. Keep the bottom edge of the caption block above y 1500. The lowest organic limit is y 1560 when a Shorts description is expanded, and long descriptions and music labels creep higher. (common practice: AdaptlyPost; my own derivation for the margin)
142. A two-line block centred at y 1325 spans roughly y 1250-1400, leaving about 160 px of clearance above the Shorts interface. Do not move the block lower than about 72% (y 1380). (my own derivation)
143. Keep every caption line inside x 60 to x 960, and preferably inside x 190 to x 890. The right-hand button column takes 84-192 px depending on platform and source. (official standard: Google 192 px; common practice: third-party 84-120 px)
144. Because the right side is the dangerous side, a centred block is limited by its right half: 540 to 888 px gives a 696 px maximum line width for Google's zone, 540 to 960 gives 840 px for TikTok's. (my own derivation)
145. Do not shift captions left of centre to dodge the buttons unless the reference does; a centred block of 700 px or less clears every published right margin. (my own derivation)
146. Keep anything important out of the top 290 px (titles, hook text): that is the largest published top margin. Add about 50 px above your designed top line for camera cut-outs. (official standard: Google 288 px; common practice: AdaptlyPost for the 50 px)
147. Platform interface sizes are not published for organic posts, they differ by device and they change. Upload a private test to each app and look, before trusting any number in Table C. (common practice: Reap; Google's own PDF says some devices may still cut elements off)
148. Why 60-75% and not the very bottom: the bottom 300-670 px is covered by the account name, description and music line, and the caption must sit just above it. (common practice: all safe-zone guides)
149. Why not dead centre: the centre is where faces and the main subject of the drawing sit. DCMP says captions must not cover faces, mouths or essential graphics. (official standard)
150. Keep the caption position fixed for the whole video. DCMP says captions "should not jump around the screen", and a fixed position lets the eye return to the same spot after each look at the picture. (official standard)
151. Move a caption only when it would cover something the viewer must see (a face, a pointing hand, a map label), and then move it for the whole shot, to one alternative position only (upper third), not to a new spot each time. (official standard: DCMP "move if it interferes"; common practice: Cursa's upper-third secondary position)
152. Better than moving the caption: tell the Director and Artist that the band y 1230-1420 is reserved, so no face, hand or key prop is staged there. Fix it in the picture, not in the caption. (my own derivation)
153. Speech-bubble or "text beside the speaker" lines for character dialogue are a different object from the running caption; while one is on screen, keep the running caption in its normal place or drop it for that line, but never show the same words twice. (my own derivation)
154. Centre-align each line. Standards disagree for television (DCMP prefers left-aligned multi-line captions; BBC and Netflix centre), and Kapwing suggests left-aligning on TikTok, but short-form practice and the reference are centred. (official standard: disagreement; common practice)
155. Centre on the frame's true centre (x 540) only if lines stay under 700 px; a wider block centred on x 540 is cut by the button column. (my own derivation)

## 11. Animating the words

156. Each word must be fully legible on the frame it appears. Entrance animation must not delay readability; guides say hook text in particular must be readable at frame one, not typed on over two seconds. (common practice: hook-writing guides via search summary)
157. Keep the entrance to 2-4 frames (66-133 ms). Remotion's template caps the word animation at 4 frames and at half the word's duration, whichever is shorter. (named practitioner: Remotion)
158. At 3 words per second a word "owns" about 333 ms before the next arrives; an entrance longer than about a third of that (110 ms) means text is always moving. (my own derivation)
159. Use a small scale: Remotion's active-word pop is 3% (1.00 to 1.03); one course suggests entering from 95% to 100% and an emphasis pop to about 105%. Tutorials that go from 0% to 130% and back in 8 frames are for single hero words, not running captions. (named practitioner: Remotion; common practice: Cursa, AEJuice)
160. Working values: ordinary word, scale 90-95% to 100% over 2-3 frames with a fade from about 40% to 100% opacity; key word, overshoot to 108-112% and settle in 4-5 frames. (my own derivation from rule 159)
161. No bounce on ordinary words. Remotion uses a heavily damped spring (damping 200, no overshoot). Bounce is an emphasis signal; spending it on every word leaves nothing for key words. (named practitioner: Remotion; my own derivation)
162. Scale from the word's own centre on the baseline (Remotion uses centre-bottom), so the word grows in place and does not push its neighbours. (named practitioner: Remotion)
163. Never slide words in from the side or bottom at this pace: lateral motion of text while it is being read drags the eye. A pure pop or fade keeps the reading position still. (my own derivation; Disabled World lists bouncing and spinning as the motions to avoid)
164. Words already on screen must not move, resize or change brightness when a new word arrives. The only moving thing in the caption at any instant is the newest word. (my own derivation)
165. If you use a "current word" highlight (karaoke), change colour only, switch it on the word's first frame, and keep the phrase steady. In the reference the key words stay red; do not add a travelling highlight on top. (common practice: BlitzCut "restrained word highlight"; my own derivation)
166. A colour change needs no animation; switch it on a frame. A 2-3 frame cross-fade is acceptable; a sweep across the letters is too slow to finish inside a 333 ms word. (my own derivation)
167. Remove a finished block on a single frame (hard cut) or with a fade of at most 2 frames. Long fade-outs overlap the next block and leave ghost words. (my own derivation from Netflix's 2-frame gap)
168. Do not animate the caption block as a whole (drifting, shaking, zooming) even when the picture shakes; captions are the still point. (my own derivation; Disabled World on vestibular discomfort)
169. Every word needs enough frames to be seen: treat any word whose own window is shorter than 4 frames (133 ms) as a timing error to inspect. Whisper's own code treats words under 0.133 s as anomalous. (named practitioner: OpenAI Whisper source code)
170. Very short words ("A", "OF", "TO") may appear together with the next word rather than alone; joining a tiny word to its neighbour avoids a 2-frame flicker. (my own derivation)
171. Apply the template to nearly every block and customise only for clarity; one course suggests the default template should cover 80-90% of captions. (common practice: Cursa)

## 12. Numbers, names, punctuation and spelling

172. Captions must match the spoken words exactly; do not paraphrase. (official standard: FCC accuracy definition)
173. Write one to ten as words and 11 and above as digits. Netflix and DCMP agree. (official standard)
174. Break rule 173 for speed and impact: years, dates, ages, money, percentages and measurements always in digits ("1066", "300 SHIPS", "40%"). Netflix allows breaking the number rule for reading speed, and always uses digits for ages; DCMP uses digits with the percent sign. Digits are also much shorter than "THREE HUNDRED" at 3 words per second. (official standard for the exceptions; my own derivation for the short-form preference)
175. Stay consistent inside a sentence: "SIX OR SEVEN", not "SIX OR 7". (official standard: Netflix, DCMP)
176. Spell out a number that begins a sentence, unless that makes three or more words or it is a date. (official standard: Netflix)
177. Decades as "1950s" with no apostrophe before the s; centuries as "20TH CENTURY". (official standard: Netflix, DCMP)
178. Use commas in numbers of five digits or more ("10,000"); four digits either way but consistently. Never put a comma in a year. (official standard: DCMP; the year clause is my own derivation)
179. One spoken number may be several recognised words ("ten sixty-six") but should be one caption token ("1066"). Map the token's start to the first spoken word's start and its end to the last word's end. (my own derivation)
180. Hold a caption containing a number 0.2-0.5 s longer where the audio allows. (common practice: Cursa)
181. Drop full stops and commas in word-pop captions; the block break and the pause do their job. No standard covers this style; subtitle standards keep punctuation, and accessibility writers criticise its loss. (common practice versus official standard - a real disagreement)
182. Keep the punctuation that changes meaning or tone: question marks, exclamation marks (rarely), apostrophes, hyphens inside words, and the percent and currency signs. (my own derivation, as a compromise for rule 181)
183. Keep apostrophes typographically correct and attached to their word ("DON'T", "KING'S"); never let an apostrophe or a closing quote start a new token or line. Whisper attaches such marks to the neighbouring word by default. (named practitioner: Whisper prepend/append punctuation defaults)
184. No colons, semicolons or dashes in captions; Netflix discourages them even in full subtitles. (official standard)
185. Show a trailing-off or a dramatic pause with the timing itself, not with three dots; Netflix uses an ellipsis only for pauses of 2 s or more. (official standard)
186. In all capitals, proper names lose their capital letter. Protect them by never splitting a name across lines, and consider the emphasis colour on a name's first appearance. (my own derivation)
187. Watch for words whose meaning depends on capitals (Turkey / turkey, Polish / polish, March / march, China / china) and for acronyms that become words. Rephrase the chunking so context makes them clear. (my own derivation)
188. Keep the spelling variety (British or American) the same across the channel; Netflix's guide fixes one variety per language file. (official standard)
189. Leave out "um" and "uh" and false starts if any survive in the voice track; DCMP allows removing them, and the BBC keeps hesitations only when they matter to character. A clean narrator read should have none. (official standard)
190. Profanity: no standard read here gives a rule for bleeping in captions; the FCC accuracy rule says captions match the audio. So if the audio is bleeped, mask the caption the same way; if it is not, platform advertiser rules, not caption standards, decide. (official standard for accuracy; my own derivation; gap in sources)
191. Never trust speech recognition for spelling. Use the approved script as the caption text and the recogniser only for timing (section 14). W3C's example of a recogniser turning "4 to 5 minutes" into "45 minutes" shows how one error reverses a meaning. (official standard: W3C WAI)
192. If you must transcribe, give the recogniser the names in advance: Whisper's initial prompt accepts a short list of proper nouns and custom vocabulary, limited to 224 tokens. (named practitioner: OpenAI documentation)
193. Proofread in three passes: (1) the caption text against the approved script, word for word; (2) every name, date and number against the script's fact sheet; (3) the rendered video with sound off, at phone size. (my own derivation; Cursa's "mute test")
194. Have someone who did not build the captions do pass 3; DCMP's first quality element is "errorless captions", and builders stop seeing their own typos. (official standard for the goal; my own derivation)
195. Sort recognised words by confidence and inspect the lowest ones first; several tools output a per-word probability, and one vendor marks low-confidence words in red for review. (named practitioner: whisper-timestamped, Whisper; common practice: Submagic)

## 13. Titles, labels and hook text inside the picture

196. Use at most three levels of text in a frame: the main line, emphasis inside it, and one small support label. More levels and the viewer cannot tell what to read first. (common practice: Cursa)
197. Only one thing should be read at a time. When a title, date card or label appears, it should replace or pause the eye's work on captions, not add to it. (my own derivation from the split-attention findings, rules 54 and 66)
198. Hook text is large and dominant near the top; captions are smaller and consistent in the lower part. Keep them in different zones so they never touch. (common practice: hook guides via search summary)
199. Hook text must be fully readable on frame one, not animating in; the first 1-3 seconds decide whether the viewer stays. (common practice: hook guides via search summary; the "1.5 second" algorithm claim is one vendor's and unverified)
200. Place hook or title text between y 300 and y 700: below the 288 px top danger zone and well above the caption band. (my own derivation from Table C)
201. Make hook text 1.5-2 times the caption size (about 90-120 px), and no more than about 100 px for multi-line text, the point where one vendor says text starts blocking the video. (my own derivation; common practice: BlitzCut for the ceiling)
202. Give any in-picture label at least 0.3 s per word and never under about 1 s; a label is read cold, without the voice helping, so it needs more time than a caption word. (official standard: BBC and Netflix minimums, applied by my own derivation)
203. Keep in-picture labels to 1-3 words (a name, a place, a year). Research favours short keywords over sentences on screen. (study: Frontiers review 2023; my own derivation)
204. If a label shows a word the narrator is saying at that moment, do not also highlight it in the caption; let one of the two carry it. (my own derivation)
205. Bring labels in on a picture cut and take them out on a cut; Netflix ends on-screen-text subtitles two frames before the shot change. (official standard)
206. A condensed heavy face (Anton, Bebas Neue, Impact) is acceptable for big title text, because size cancels the condensed-width reading penalty that matters at caption size. (my own derivation from rule 76)
207. Lettering that is part of the drawing (signs, scrolls, maps) belongs to the Artist; keep it away from the caption band and do not restyle it to match captions. WCAG treats incidental text in a picture as outside its contrast rule. (official standard for the exemption; my own derivation)
208. Test the first three seconds with the sound off at phone-feed size before export. (common practice: hook guides via search summary)

## 14. Word-timing tools

### Table D - word-timing tools compared

| Tool | How it gets word times | Can align a known script? | Reported accuracy | Known problems | Licence / status |
|---|---|---|---|---|---|
| OpenAI Whisper (`word_timestamps=True`) | cross-attention weights of selected "alignment heads", median filter (width 7), dynamic time warping, then duration heuristics; times rounded to 0.01 s | no (transcribes) | 78.9% precision / 52.1% recall (AMI) and 85.4 / 62.8 (Switchboard) at a 200 ms collar in the WhisperX paper; one benchmark says its word times run about 150 ms early | not trained to output word times; initial timestamp tends to 0.0 so first words appear early; stalls on a word then rushes; pauses folded into the next word; hallucination and repetition in silence; drift over long audio | MIT; the hosted `whisper-1` word-timestamp API is deprecated with shutdown on 26 Feb 2027 |
| faster-whisper | same method, faster engine (CTranslate2) | no | same model accuracy; up to 4x faster | default beam 5 differs from Whisper's; the voice-activity filter only removes silence over 2 s by default | MIT |
| whisper-timestamped | DTW on cross-attention, done as it decodes; gives per-word confidence | no | not quantified | fillers Whisper drops shift the next word unless `detect_disfluencies` is on; voice-activity filter can misfire | called experimental by its authors |
| WhisperX | Whisper text, then forced alignment of each segment with a wav2vec2 phoneme model inside voice-activity boundaries | partly (aligns given segments) | 84.1 / 60.3 (AMI), 93.2 / 65.4 (Switchboard) at 200 ms; on TIMIT 52.7% of word boundaries within 25 ms, 82.4% within 50 ms, median error 23.5 ms | words with characters outside the model's alphabet ("2014.", "£13.60") get no time; needs a language-specific model; weaker in noise; bigger alignment model "not that helpful" | BSD-style open source |
| stable-ts | Whisper word times, then silence suppression, optional `refine()` (down to 20 ms precision) | yes: `model.align(audio, text, language='en')` | not quantified | development paused and the repository archived read-only; some features ignored on faster-whisper models | MIT |
| Montreal Forced Aligner (MFA) | classic acoustic model (Kaldi) plus pronunciation dictionary; aligns phones and words | yes: `mfa align_one` for a single file | best in the comparison read: TIMIT 72.8% within 25 ms, 89.4% within 50 ms, 97.4% within 100 ms, median error 12.5 ms | every word must be in the dictionary or go through a letter-to-sound model; not meant for single long or noisy files; single-file failures need a wider beam; can drift on long inputs; heavier install (Conda) | MIT |
| CTC forced alignment (torchaudio MMS_FA, `ctc-forced-aligner`) | a CTC speech model's frame probabilities plus the known text; about 20 ms frames (inferred) | yes | MMS on TIMIT: 43.5% within 25 ms, 75.7% within 50 ms, median 29.3 ms | CTC output is "peaky" so boundaries are ambiguous and words tend to start late; text must be normalised (lowercase letters only, numbers written out); torchaudio's tutorial API was deprecated in 2.8 and removed in 2.9; default model of `ctc-forced-aligner` is CC-BY-NC (non-commercial) | package BSD; model non-commercial |
| Gentle | Kaldi-based "robust yet lenient" aligner with a local web page and command line | yes: `python3 align.py audio.mp3 words.txt` | not quantified in what I read | old project; runs via Docker or source on Mac/Linux; options not documented on the page | MIT |
| aeneas | synthesises the text with a speech engine and time-warps it against the real audio (MFCC + DTW) | yes, but for sentences | none given | its authors say it "was not designed with word-level alignment in mind" and is worse than recogniser-based aligners | AGPL-3.0 |
| CrisperWhisper | Whisper fine-tuned and re-tokenised so pauses are separate; pause time shared between neighbours up to 160 ms | no | F1 84.7 vs WhisperX 76.7 vs Whisper 74.7 (synthetic set, 200 ms collar); in noise 79.5 vs 59.0 vs 68.3 | research model; removes tokens under 50 ms | research release |

209. Do not transcribe; align. The team has the approved script, so the task is forced alignment of known words to the audio, which removes spelling errors, wrong names and missed words in one step. (my own derivation; the Rousso et al. paper notes transcripts are the bottleneck aligners exist to remove)
210. First choice for accuracy on a clean single-narrator read: Montreal Forced Aligner. In the one head-to-head comparison read, it beat WhisperX and MMS at every tolerance (89% of word boundaries within 50 ms on TIMIT against 82% and 76%). (study: Rousso et al. 2024)
211. One 30 fps frame is 33 ms. With MFA about 73% of word boundaries land within 25 ms (inside one frame) and about 89% within 50 ms; with WhisperX about 53% and 82%. Expect roughly one word in ten (MFA) to one in five (WhisperX) to be more than a frame and a half off before checking. (study: Rousso et al. 2024; my own derivation for the framing - those corpora are not narration)
212. Simplest route that stays in Python: stable-ts `model.align(audio, script_text, language='en')`, then `refine()`. It is one call and returns word times for your exact text, but the project is archived, so pin the version. (named practitioner: stable-ts documentation)
213. WhisperX is the middle route: good timing from wav2vec2 alignment, but any token with digits or symbols gets no time at all. (named practitioner: WhisperX README)
214. Because of rule 213, make an "alignment text" in which every number, symbol and abbreviation is written as spoken words ("1066" becomes "ten sixty six", "40%" becomes "forty percent"), align that, then map the times back onto the display text. CTC aligners need the same: lowercase letters and apostrophes only. (named practitioner: WhisperX README, torchaudio tutorial; my own derivation for the mapping)
215. For MFA, add every unusual name and old place name to the pronunciation dictionary, or pass a letter-to-sound model, before aligning; history scripts are full of out-of-dictionary words, and MFA's guidance is to add pronunciations that match your data. (named practitioner: MFA documentation)
216. Feed aligners 16 kHz, 16-bit, mono WAV. MFA's tools work at 16 kHz and other formats are converted anyway. (named practitioner: MFA documentation)
217. Align the final voice file, after all cuts and speed changes. Any edit to the audio after alignment shifts every later word. (my own derivation)
218. If MFA fails on a single long file, raise the beam (the documentation suggests `--beam 100`) or split the audio at sentence pauses and align each piece. Splitting also stops drift: MFA's mean error on one corpus exploded to 976 ms from a few long drifting files while its median stayed 13.6 ms. (named practitioner: MFA troubleshooting; study: Rousso et al. 2024)
219. If you use plain Whisper word times anyway, set `condition_on_previous_text=False` (WhisperX defaults to this to reduce hallucination and repetition loops) and pass the names in `initial_prompt`. (named practitioner: WhisperX README, Whisper source)
220. Turn on a voice-activity filter, and in faster-whisper lower `min_silence_duration_ms` to about 500, because its default only removes silences longer than 2 s. Whisper invents words in silence. (named practitioner: faster-whisper README)
221. In Whisper with word timestamps, `hallucination_silence_threshold` (for example 2 s) skips silent stretches where a hallucination is detected. (named practitioner: Whisper source)
222. Expect the first word after any pause to be wrong more often than any other. Whisper folds the pause into the next word's start, and its own code contains special repair rules for the first word after a pause and for words longer than twice the median. (named practitioner: Whisper `timing.py`; study: CrisperWhisper paper)
223. Expect the first word of the file to start at or near 0.00 s regardless of when speech begins: Whisper tends to predict round initial timestamps. stable-ts pads segments with " ..." to fight this. Always check word one by ear. (named practitioner: Whisper discussion 435, stable-ts)
224. Expect the last word before a pause to be stretched to the end of the pause. Clip any word's end to its start plus a sensible maximum (Whisper uses twice the median word length, with the median capped at 0.7 s; stable-ts uses 3 s as its absolute maximum). (named practitioner: Whisper `timing.py`, stable-ts)
225. For captions that build, only each word's start time matters for when it appears; end times matter only for clearing the block and for joining gaps. Spend checking effort on starts. (my own derivation)
226. Where two words are separated by a short pause, a caption word may simply stay until the next starts. CrisperWhisper shares pauses between neighbours up to 160 ms and treats longer gaps as real pauses; use the same threshold to decide what counts as a pause. (study: CrisperWhisper; my own derivation)
227. Start times must be strictly increasing and no later word may start before an earlier one ends by more than a few milliseconds. Sort and assert this in code before rendering. (my own derivation)
228. Snap word times to frame times by rounding down (floor) to the frame that contains the start, not to the nearest frame, so a word never appears after it is heard. (my own derivation from rules 34-36)
229. Larger alignment models do not buy better timing: the WhisperX authors found the large wav2vec2 model gave no consistent gain over the base one. Larger Whisper models do improve the text. (study: WhisperX paper; named practitioner: README)
230. wav2vec2-based alignment degrades in noise more than Whisper-based timing (WhisperX F1 fell from 76.7 to 59.0 on noisy data). Align the dry voice track before music and sound effects are mixed in. (study: CrisperWhisper paper; my own derivation)
231. Do not use aeneas for word timing, and treat Gentle as a fallback only: aeneas says of itself it was not designed for word level, and Gentle's accuracy was not documented in anything read. (named practitioner: aeneas README; gap for Gentle)
232. Check licences before shipping: the default model of `ctc-forced-aligner` is non-commercial (CC-BY-NC), aeneas is AGPL. (named practitioner: project READMEs)

### Checking the timings

233. Flag automatically, then inspect by hand, every word that: lasts under 0.133 s, lasts over 2 s, has probability under 0.15 (if the tool gives one), or starts within 2 frames of the previous word. The first three are Whisper's own anomaly thresholds. (named practitioner: Whisper `transcribe.py`)
234. Also flag any gap between consecutive words longer than 0.5 s and confirm by ear that it is a real pause. (my own derivation; stable-ts splits on 0.5 s gaps)
235. Compare the aligned word list against the script by count and order. Every script word must have exactly one time; a missing or duplicated word means the aligner skipped or hallucinated. (my own derivation)
236. Make a click track: put a short tick at every word start, mix it with the voice, and listen at half speed. Late or early ticks are obvious to the ear long before they are obvious in a caption. (my own derivation)
237. Look at the waveform or spectrogram with word boundaries drawn on it; whisper-timestamped can plot the alignment with boundary lines for exactly this. (named practitioner: whisper-timestamped)
238. Run two different methods (for example MFA and stable-ts) and list the words whose start times differ by more than 60 ms (2 frames). Agreement is cheap evidence; disagreement tells you where to listen. (my own derivation; stable-ts offers a compare-by-result function)
239. Step through the first 3 seconds, every sentence start and every highlighted word frame by frame in the rendered video with audio scrubbing. Those are the places an error is most visible. (my own derivation)
240. Measure the tool's average bias once against 20-30 hand-marked word starts from a real narration, then apply it as a single global offset. Different tools are biased in different directions (rule 38). (my own derivation from the FA-Bench finding)
241. Save the corrected word timings as a JSON file next to the audio and render only from that file, so a hand fix is never lost by re-running the aligner. stable-ts and the others can all write JSON. (named practitioner: stable-ts; my own derivation)

## 15. Drawing the text in code

242. Position words using advance widths, not bounding boxes. Pillow's `getlength()` returns the advance (where the next text should start) at 1/64 px precision; `getbbox()` includes glyph overhang and changes with the letters. (named practitioner: Pillow documentation)
243. Never add up separately measured word widths: because of kerning, the sum differs from the width of the whole string. Pillow's documented fix is to measure a prefix that includes the next character and subtract that character's width. (named practitioner: Pillow documentation)
244. Simplest correct method: for each word, x-position = line start + `getlength(text of the line up to that word)`. Then every word sits exactly where it would in the fully drawn line. (my own derivation from rule 243)
245. Centre a line with the advance width of the whole final line, computed once per block. Centring with bounding boxes makes the line shift by a pixel or two depending on its first and last letters. (my own derivation from rule 242)
246. Anchor text on the baseline, not the top: use Pillow anchors ending in "s" (for example "ls" or "ms"). The documentation recommends font-metric anchors (a, s, d) because top and bottom anchors change with the specific letters. (named practitioner: Pillow text-anchors documentation)
247. For optical vertical centring of capitals, centre on the cap height (baseline minus half the cap height), not on ascender-to-descender, which leaves capital-only text sitting high. (my own derivation)
248. Check which layout engine Pillow is using: with Raqm (HarfBuzz) you get full shaping, OpenType features and fractional advances; with basic layout advances are whole pixels and features are not supported. `PIL.features.check_feature("raqm")` tells you. On Windows it is often missing. (named practitioner: Pillow documentation)
249. Shaping (choosing and positioning glyphs with kerning and ligatures) is HarfBuzz's job; it does not break lines or lay out paragraphs. Line breaking is yours to do, by the rules in section 2. (named practitioner: HarfBuzz documentation; the line-breaking clause is general knowledge the page did not spell out)
250. Pillow has no letter-spacing option in the documentation read. To track capitals, draw letter by letter, advancing by each kerned advance plus the tracking amount, or use Skia or Pango, which handle spacing natively. (my own derivation; gap)
251. Since the team's Artist already draws with Skia, prefer Skia for captions too: one renderer means one anti-aliasing and colour pipeline for picture and text. (my own derivation)
252. In Skia set the outline paint's join to round; the default is mitre, which spikes at sharp corners. (named practitioner: Skia SkPaint reference)
253. A stroke is centred on the letter's edge, so half of it falls inside the letter. Draw the stroke first at twice the visible outline width, then the fill on top; the visible outline is then the outer half. (named practitioner: Remotion's stroke-behind-fill method; the "centred" behaviour is general graphics knowledge, not stated on the Skia page read - verify with a test render)
254. In Pillow, pass `stroke_width` and `stroke_fill` to `text()` and confirm on a test image how many pixels of outline you actually get outside the letter, and whether its corners are round. (named practitioner: Pillow documentation for the parameters; the behaviour is a gap to test)
255. Do not build outlines by drawing the text eight times at offsets: corners come out square and diagonal strokes thin. Use a real stroker (Skia stroke, Pillow `stroke_width`) or a blurred-and-thresholded mask. (my own derivation)
256. Soft shadow: draw the text in black onto a transparent layer, blur it (radius about 8-10% of font size), raise its opacity, and composite it under the outline. (my own derivation)
257. Turn hinting off for animated text. Hinting snaps outlines to the pixel grid at the final pixel size, so a word that scales from 92% to 100% is hinted differently on every frame and shimmers; Skia's guidance is to leave text that is art unhinted. (named practitioner: Skia "Raster Tragedy" design note; my own derivation for the shimmer)
258. Turn on sub-pixel positioning (fractional glyph positions) so that centred lines and scaled words land where the maths says, not on the nearest whole pixel. With whole-pixel positions, a slowly scaling word jitters by a pixel. (my own derivation; Pillow gives fractional advances only under Raqm; the Skia Font page could not be opened)
259. For a scale pop, re-draw the vector text at each frame's size (with hinting off) or draw it once at 2x and scale the bitmap down with a good filter; never scale a 1x bitmap up, which blurs the edges. (my own derivation)
260. Keep static words bit-for-bit identical from frame to frame: render each finished word once, cache the image, and paste it at the same whole-pixel position. Re-rendering identical text with tiny floating-point differences causes edge flicker after video compression. (my own derivation)
261. Use grey-scale anti-aliasing, never LCD sub-pixel (coloured-fringe) anti-aliasing, for video: the colour fringes assume a particular screen layout and turn into coloured edges after encoding. (named practitioner: FreeType notes say LCD rendering needs linear blending to control fringes; my own derivation for video)
262. Correct blending of anti-aliased text is done in linear light with gamma correction; blending coverage directly in sRGB makes dark-on-light text look heavy and light-on-dark text look frail. (named practitioner: FreeType documentation)
263. Skia blends in the destination colour space and says linear blending is optional for ordinary grey-scale glyphs. For bold white captions with a dark outline the difference is small; what matters is to use one method everywhere and judge on a phone. (named practitioner: Skia design note; my own derivation)
264. Composite text layers with premultiplied alpha (colour already multiplied by opacity), and convert consistently when moving between Skia, NumPy and Pillow. Mixing premultiplied and straight alpha produces dark or light halos around letters, which look like a dirty outline. None of the pages read covered this; it is standard graphics practice. (my own derivation; gap)
265. Render captions at the final 1080x1920 size, not on a smaller canvas scaled up, and write frames losslessly (PNG or raw) into the encoder so text edges are compressed only once. (my own derivation)
266. Check a real upload: platforms recompress, and 1-2 px outlines and saturated red edges are the first things to smear. One vendor calls 1-2 px outlines unreliable. (common practice: BlitzCut; my own derivation)
267. Write the caption style as named constants in one place (font file, size, tracking, outline width, shadow, colours, y position, max width, pop frames) and build every block through one function, so the look cannot drift between videos. (my own derivation; DCMP's "consistent" element)

---

## Disagreements between sources (stated plainly)

- Case: DCMP, BBC, Netflix and Kapwing say mixed case; every short-form "style" breakdown, and the reference channel, use all capitals. Research splits: capitals are slower in long passages (the standards' basis), faster for glanced single words (MIT AgeLab) and more legible at very small sizes (Arditi and Cho).
- Line length: Netflix and TED 42 characters, DCMP 32, BBC 68% of width with no count; short-form practice is about 15 characters.
- Reading rate: DCMP 130-160 words per minute "optimally"; BBC 160-180; Netflix 20 characters per second (roughly 200 words per minute and more); a vendor claims 180-200 for TikTok. Research (Szarkowska) supports the faster end for fluent adults.
- Minimum duration: Netflix 20 frames (and its own two pages write that as 5/6 s and 4/5 s), DCMP 1.33 s, BBC 0.3 s per word, vendors 1 s.
- Alignment: DCMP prefers left-aligned multi-line captions; BBC, Netflix and short-form practice centre; Kapwing suggests left-aligning on TikTok.
- Weight: DCMP "medium" (with a box); short-form practice bold to black (no box).
- Contrast method: accessibility voices and vendors rank the box above the outline; the reference look and most Shorts use an outline. No controlled study settles it.
- Punctuation: standards keep it; word-pop captions drop it.
- Caption size: vendor numbers range from 48 px to 10% of frame height (192 px) for the same job, because some mean font size and some mean block height.
- Safe zones: Google's official ad zone keeps text above y 1248; third-party organic measurements allow down to about y 1600-1620. The reference position (y 1325) sits between the two.
- Font used by named creators: The Bold Font, Montserrat Black and Anton are all claimed for Hormozi; Komika Axis and CCSignLanguage for MrBeast; whether Komika Axis is free for commercial use.
- Width: MIT AgeLab found condensed type slower; the newer Hormozi look uses condensed Anton.
- Retention: vendors assert dynamic captions raise retention; the one vendor article that examined its own claim admits there is no controlled test.
- Best aligner: classical MFA beat WhisperX and MMS in Rousso et al. 2024; a 2026 pre-print says a fine-tuned Whisper aligner beats MFA (11.6 ms against 18.2 ms on TIMIT; 16.0 ms against 36.5 ms on phone calls). Both agree plain CTC aligners start words late.
- Sample size in Glasser et al.: the paper's results section says 14 participants; a search summary said 28. I used the paper.

---

## Pages actually read (title and URL)

Read means the page was fetched and its content reported back through the fetch tool's summariser; three were PDFs read directly.

1. Netflix - English Timed Text Style Guide - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-Timed-Text-Style-Guide
2. Netflix - Timed Text Style Guide: General Requirements - https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements
3. Netflix - Timed Text Style Guide: Subtitle Timing Guidelines - https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines
4. W3C - Understanding SC 1.4.3 Contrast (Minimum) - https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
5. W3C - Understanding SC 1.4.6 Contrast (Enhanced) - https://www.w3.org/WAI/WCAG21/Understanding/contrast-enhanced.html
6. W3C - Understanding SC 2.3.1 Three Flashes or Below Threshold - https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html
7. W3C - Understanding SC 2.2.2 Pause, Stop, Hide - https://www.w3.org/WAI/WCAG21/Understanding/pause-stop-hide.html
8. W3C WAI - Captions/Subtitles - https://www.w3.org/WAI/media/av/captions/
9. DCMP - Captioning Key (index) - https://dcmp.org/learn/captioningkey
10. DCMP - Captioning Key: Text - https://dcmp.org/learn/597-captioning-key---text
11. DCMP - Captioning Key: Presentation Rate - https://dcmp.org/learn/601-captioning-key---presentation-rate
12. DCMP - Captioning Key: Elements of Quality Captioning - https://dcmp.org/learn/599-captioning-key---elements-of-quality-captioning
13. DCMP - Captioning Key: Numbers - https://dcmp.org/learn/606-captioning-key---numbers
14. DCMP - Captioning Key: Presentation Rate Research (only a pointer to a PDF) - https://dcmp.org/learn/605-captioning-key---captioning-presentation-rate-research
15. Cornell LII - 47 CFR 79.1 Closed captioning of televised video programming - https://www.law.cornell.edu/cfr/text/47/79.1
16. Clevercast - BBC Subtitling Guidelines (summary) - https://clevercast.com/bbc-subtitling-guidelines
17. University of California - Captioning Best Practices - https://ucop.edu/electronic-accessibility/standards-and-best-practices/ecourse-accessibility-checklist/captioning-best-practices.html
18. TED - Subtitling tips - https://www.ted.com/participate/translate/subtitling-tips
19. Forasoft - Lip sync and ITU-R BT.1359 tolerance windows - https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows
20. Szarkowska and Gerber-Moron 2018, "Viewers can keep up with fast subtitles", PLOS ONE (first 100,000 characters) - https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199331
21. Glasser et al. 2021, "Effect of Caption Width on the TV User Experience by Deaf and Hard of Hearing Viewers" (PDF, read in full) - https://par.nsf.gov/servlets/purl/10253921
22. UC San Diego - "Don't Believe What You Read (Only Once)" press release on Schotter, Tran and Rayner - https://today.ucsd.edu/story/dont_believe_what_you_read_only_once_speed_reading_apps_may_impair_reading
23. Frontiers in Psychology 2023 - Two types of redundancy in multimedia learning: a literature review (first 100,000 characters) - https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1148035/full
24. Nielsen Norman Group - Glanceable fonts (MIT AgeLab study) - https://www.nngroup.com/articles/glanceable-fonts/
25. Disabled World - Karaoke captions - https://www.disabled-world.com/disability/accessibility/karaoke-captions.php
26. 3Play Media - Verizon Media and Publicis Media find viewers want captions - https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/
27. Kapwing - Subtitle statistics - https://www.kapwing.com/resources/subtitle-statistics
28. Kapwing - Font for subtitles - https://www.kapwing.com/resources/font-for-subtitles/
29. Kapwing - Social media caption styles, a complete guide - https://www.kapwing.com/resources/social-media-captions-styles-a-complete-guide/
30. Kapwing - YouTube Shorts safe zones (no numbers on page) - https://www.kapwing.com/video-editor/youtube-shorts/safe-zone
31. Reap - YouTube Shorts, Reels and TikTok safe zones - https://reap.video/blog/short-form-video-safe-zones
32. AdaptlyPost - Social media safe zones 2026 - https://adaptlypost.com/en/blog/social-media-safe-zones-2026-complete-guide
33. Google - Universal Video Ad Safe Zones (PDF, read directly) - https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf
34. Google Ads Help - Use square and vertical video (numbers only in an image) - https://support.google.com/google-ads/answer/9128498?hl=en
35. ManyPixels - TikTok ad sizes and specs with measured safe zones - https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs
36. Submagic - How to make Alex Hormozi captions - https://www.submagic.co/blog/how-to-make-alex-hormozi-captions
37. Submagic - How to make captions like MrBeast - https://www.submagic.co/blog/how-to-make-captions-like-mrbeast
38. Opus - Video caption design and placement - https://www.opus.pro/blog/video-caption-design-placement
39. BlitzCut - Instagram Reels Untertitel Schriftgroesse (font size) - https://blitzcutai.com/de/blog/instagram-reels-untertitel-schriftgroesse
40. BlitzCut - Word-by-word captions vs full-sentence captions - https://blitzcutai.com/blog/word-by-word-captions-vs-full-sentence-captions
41. BlitzCut - Caption background vs outline vs shadow - https://blitzcutai.com/blog/caption-background-vs-outline-vs-shadow
42. CapCut - Text-on-screen timing - https://www.capcut.com/create/caption-timing-viewer-attention
43. Cursa - Caption systems and kinetic text for clarity - https://cursa.app/en/page/caption-systems-and-kinetic-text-for-clarity
44. Remotion - Popping word captions - https://www.remotion.dev/elements/captions/popping-word-captions.md
45. Remotion - createTikTokStyleCaptions - https://www.remotion.dev/docs/captions/create-tiktok-style-captions
46. Practical Typography (Butterick) - Letterspacing - https://practicaltypography.com/letterspacing.html
47. Practical Typography (Butterick) - All caps - https://practicaltypography.com/all-caps.html
48. Montserrat project - https://github.com/JulietaUla/Montserrat
49. Poppins project - https://github.com/itfoundry/Poppins
50. Google Fonts repository - ofl/bangers - https://github.com/google/fonts/tree/main/ofl/bangers
51. DaFont - The Bold Font - https://www.dafont.com/the-bold-font.font
52. DaFont - Komika Axis - https://www.dafont.com/komika-axis.font
53. Mark Simonson Studio - Proxima Nova - https://www.marksimonson.com/fonts/view/proxima-nova
54. Microsoft - Font redistribution FAQ - https://learn.microsoft.com/en-us/typography/fonts/font-faq
55. Bain et al., WhisperX paper - https://arxiv.org/html/2303.00747v2
56. WhisperX repository - https://github.com/m-bain/whisperX
57. OpenAI Whisper discussion 684 (WhisperX announcement thread) - https://github.com/openai/whisper/discussions/684
58. OpenAI Whisper discussion 435 (Improving timestamp accuracy) - https://github.com/openai/whisper/discussions/435
59. OpenAI Whisper - transcribe.py - https://github.com/openai/whisper/blob/main/whisper/transcribe.py
60. OpenAI Whisper - timing.py - https://raw.githubusercontent.com/openai/whisper/main/whisper/timing.py
61. OpenAI - Speech to text guide - https://developers.openai.com/api/docs/guides/speech-to-text
62. faster-whisper repository - https://github.com/SYSTRAN/faster-whisper
63. stable-ts repository page - https://github.com/jianfch/stable-ts
64. stable-ts README (raw, first 100,000 characters) - https://raw.githubusercontent.com/jianfch/stable-ts/main/README.md
65. whisper-timestamped repository - https://github.com/linto-ai/whisper-timestamped
66. CrisperWhisper paper - https://arxiv.org/html/2408.16589v1
67. Rousso et al. 2024, "Tradition or Innovation: A Comparison of Modern ASR Methods for Forced Alignment" - https://arxiv.org/html/2406.19363v1
68. "Where Words Begin and End" (abstract page) - https://arxiv.org/abs/2610.17782
69. FA-Bench (abstract page) - https://arxiv.org/abs/2609.32396
70. Montreal Forced Aligner - alignment workflow - https://montreal-forced-aligner.readthedocs.io/en/latest/user_guide/workflows/alignment.html
71. Montreal Forced Aligner - troubleshooting - https://montreal-forced-aligner.readthedocs.io/en/latest/user_guide/troubleshooting.html
72. torchaudio - CTC forced alignment API tutorial - https://docs.pytorch.org/audio/stable/tutorials/ctc_forced_alignment_api_tutorial.html
73. ctc-forced-aligner repository - https://github.com/MahmoudAshraf97/ctc-forced-aligner
74. Gentle repository - https://github.com/lowerquality/gentle
75. aeneas repository - https://github.com/readbeyond/aeneas
76. Pillow - ImageFont module - https://pillow.readthedocs.io/en/latest/reference/ImageFont.html
77. Pillow - Text anchors - https://pillow.readthedocs.io/en/stable/handbook/text-anchors.html
78. Pillow - ImageDraw module - https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html
79. Skia - The Raster Tragedy in Skia - https://docs.skia.org/docs/dev/design/raster_tragedy/
80. Skia - SkPaint class reference - https://api.skia.org/classSkPaint.html
81. FreeType - notes on text rendering, gamma and stem darkening - https://freetype.org/freetype2/docs/hinting/text-rendering-general.html
82. HarfBuzz - What is HarfBuzz? - https://harfbuzz.github.io/what-is-harfbuzz.html

Seen only as search-engine summaries, NOT opened (rules that lean on them are marked "via search summary"): ITU-R BT.1359 itself; Adesope and Nesbit 2012; Yue, Bjork and Bjork 2013; Arditi and Cho 2007; Primativo et al. 2016; Legge and Bigelow 2011; the TU Delft drop-shadow thesis; W3C text-tracks mailing-list thread (Vogler); Meta's 14% / 35% / 6% Reels ad margins; the Instapage caption A/B test; MrBeast font blogs; hook-writing guides; Captions.ai keyword-highlight guide; McAuliffe et al. 2017 and the MFA 3.0 pre-print.

Tried and failed (not counted): BBC Subtitle Guidelines on bbc.co.uk and its GitHub and archive copies (blocked or 404); the 2009 BBC online subtitling PDF (410); eCFR (redirect to a block page); Ofcom access-services guideline (403); Channel 4 subtitle PDF (downloaded but could not be converted to text on this machine); PubMed and PubMed Central pages (cookie and robot checks); Google Fonts specimen and licence pages for Montserrat and Anton (script-only pages); Utah State caption quality page (404); Skia Python Font reference (404); two blog pages (404).

---

## Honest notes on gaps

1. The BBC Subtitle Guidelines, the most detailed public standard and the only one with real guidance on cumulative (building) subtitles, colours and line breaks, could not be opened. Everything marked BBC here comes from two secondary summaries. The BBC speaker colours in rule 120 are from memory. Someone should read the original in a browser and correct Table A.
2. No controlled study of word-by-word or building captions on short vertical video exists in what I found. The nearest evidence is Glasser et al. (one-word captions, 14 deaf and hard-of-hearing students, television clips) and subtitle eye-tracking on films. Every claim about retention from caption style is unverified marketing.
3. Nothing found on the optimal recognition point (where in a word the eye should land) as applied to captions, and nothing on how much time per word building captions need. Rules 158 and 169 are my arithmetic.
4. Caption lead or lag relative to audio has no caption-specific research here. Rules 35-39 borrow lip-sync thresholds (ITU-R BT.1359, read only through a tutorial page) by analogy.
5. Outline width as a percentage of text size has no standard and no study; the 5-7% figure comes from one vendor blog and one open-source template agreeing.
6. Outline versus shadow versus box: opinion only; the one study seen (in a search summary) tested drop shadow alone.
7. Minimum size by visual angle (rule 93) rests on a legibility figure seen in a search summary and on my assumptions about phone width (68 mm) and viewing distance (35 cm). Change those and the pixels change.
8. Safe zones: only Google's advertising PDF is an official document I read. All organic Shorts, Reels and TikTok numbers are third-party measurements that disagree with each other and go stale. Meta's and TikTok's own figures were not read directly.
9. Named-creator styles (Hormozi, MrBeast) are all second-hand from tool vendors; no statement from the creators or their editors was found. No breakdown of specific educational or history channels' caption settings was found at all.
10. Font licences: only Montserrat (OFL 1.1) was confirmed in words. Poppins and Bangers were confirmed by the presence of an OFL file. Anton, Bebas Neue and Atkinson Hyperlegible were not confirmed. Komika Axis and The Bold Font have unclear commercial terms. Proxima Nova's video terms need asking.
11. Aligner accuracy numbers come from conversational and read-speech research corpora (TIMIT, Buckeye, AMI, Switchboard), not from fast studio narration. A clean single narrator should do better, but that is an expectation, not a measurement. The two 2026 pre-prints were read as abstracts only.
12. Gentle: accuracy, output fields and options were not documented on the pages read. MFA's beam and retry-beam defaults were not found.
13. Rendering: nothing read covered premultiplied alpha, shimmer of scaling text, Pango, letter-spacing support in Pillow, whether Pillow accepts fractional coordinates, the exact geometry of Pillow's `stroke_width`, or Skia's sub-pixel font settings. Rules 250-260 and 264 are standard graphics practice stated from my own knowledge and must be confirmed with test renders.
14. Profanity and bleeping in captions: no rule found in any standard read.
15. Colour-blind safety of red emphasis: WCAG's warning about red on dark was read; no data on how visible a red word with a dark outline over a cartoon is to protanopic viewers. Simulate it.
16. Most pages were read through an automatic summariser, which can drop or blur details. Numbers that matter (Tables A, C, D) should be spot-checked against the originals before they are written into code as constants.
17. The reference channel itself was not measured here. Its real font, size, tracking, outline width, block width and pop timing should be measured from frames and should overrule any general number above.
