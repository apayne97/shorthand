# Shorthand theory review

The sign set is mostly sound-based and has some good ideas. The main problems are gaps (no sign for w, y or the commonest words), several signs that cannot be told apart at speed, and some blends that cost more than the sounds they replace. Suggested changes are at the end.

**Priority: clarity over speed.** Your handwriting is not very neat, so the suggestions accept some lost speed to keep signs readable when drawn roughly.

This review sees only the sign shapes in `symbols.json` and `preview.png`, not how you write them. If your notebook has rules (when vowels are dropped, how signs join), some points below may already be handled.

## 1. Design principles from established systems

| Principle | What the systems do |
|---|---|
| Sounds or spelling | Pitman and Gregg write sounds and drop silent letters [1][2]. Teeline is built on spelling, using cut-down cursive letters, so there is less to learn [3]. |
| Stroke economy | Every pen lift counts: one Pitman teaching site treats a lift as costing about as much as a stroke [4]. |
| Easy strokes | Gregg follows the slant and curves of longhand and avoids sharp angles [2]. Pitman aims for outlines with no awkward movements and limits runs of strokes in one direction [4]. |
| Voiced and unvoiced pairs | One shape for both, with one consistent modifier: thickness in Pitman (p/b, t/d) [1][5], length in Gregg [2][6]. |
| Vowels | Pitman uses dots and dashes beside the stroke, usually left out; position against the ruled line hints at the vowel [1][4]. Gregg writes circles and hooks inside the word [2]. Teeline drops most vowels inside words and keeps first and last ones [3]. |
| Blends and modifications | Pitman adds r, l, n, f/v, t/d and more by hooking, halving or doubling a stroke [1]. Teeline lengthens some letters to add r and merges pairs such as PL and CM [3]. |
| Brief forms | Common words get cut to a fragment (Gregg writes "can" as just k) [2]. Later editions of both Gregg and Pitman shortened their lists to reduce memory load [1][2]. |
| Joining | Sounds are joined in order, in one outline per word [2][4]. Gregg also joins common phrases [2]; Pitman does the same [1]. |
| Legibility | No stroke in Pitman stands for two sounds [4]. Vowels are added where context will not help, as in names [4]. |

A common thread: the cheapest signs go to the commonest sounds and words, and two signs may look alike only if context always separates them.

## 2. Your system against those principles

### What already works
- **Negation is one rule.** The `nt` shape is added to did, can, will, would, don't and others. (`hasn't` is the exception: it takes only a slash.)
- **Size pairs.** `f`/`v` (small and large arc) and `n`/`m` (short and long line) work the way Gregg's length pairs do. Their sizes differ by more than two to one, but check that yours still do when written quickly.
- **Cheap common vowels.** `iː` is a dot, `ɪ` a small circle, `aɪ` a short line.
- **Good blends.** `pr`, `pl`, `br`, `sk`, `skr`, `str` and `lr` are far shorter than their parts.
- **Composition.** `with` is the ɪ circle on the `th` stroke, which is easy to remember.

### Missing sounds and words
Frequencies are shares of all sounds in conversational American English [7].

- **No `w` (2.8%) or `y` (1.1%).** `w` is as common as `z`, mostly at the start of words. It exists only inside `wɪ` and `wʌ`.
- **No schwa /ə/ (7.3%, the commonest sound).** Leaving it out is a good choice, but it should be a stated rule.
- Also absent: /ɔː/ as in "thought", the vowel of "nurse" and "butter", and /ʒ/ as in "measure" (rare).
- **No sign for "the", "and", "a", "to", "of", "you", "that", "is", "we", "they", "be" or "not".** These are probably the largest single loss of speed. You have signs for much rarer items such as `outscale`, `-mance` and `-cious`.

### Signs that cannot be told apart
Found by comparing the stroke paths, then checked against the preview.

| Signs | Problem | Severity |
|---|---|---|
| `what`, `was`, `wʌ` | Same shape; `what` sits only 51 grid units higher. | High: both words are common and fit similar sentences. |
| `he did`, `she did` (and the `didn't` forms) | Differ only in the angle of a tiny tick. | High: context often will not say which. |
| `ns`, `-ence`, `-ness` | Same angle shape, slightly different size and slope. | Medium |
| `ks`, `kt`, `can` | `k` plus a small mark; only its place inside the angle differs. | Medium |
| `day`/`eɪ`, `without`/`th` | Height only (about 90 to 100 units, half the step between tall and short signs). Unreadable on unlined paper. | Medium |
| `hour`, `æ` | Identical, and the sounds are unrelated. | Medium |
| `-ade`, `has to` | Both are the same fish-shaped loop (by eye). | Medium |
| `g`, `æ` | A C and an O: a fast `g` that closes becomes a vowel. | Medium |
| `-ed`, `t`; `n't`, `nt`; `v`, `-ive` | Size only. | Low: the sounds are related and position in the word helps. |
| `do`, `b`; `sk`, `her` | Near lookalikes separated by size or height. | Low |
| `-ment`, `-mance` | Mirror hooks, above and below the line. | Low |
| `am`/`m`, `if`/`f`, `minute`/`mn`, `is to`/`st`, `play`/`pl` | Identical. | Fine: these are normal brief forms. |

### Cost against frequency
Ink length on your grid is a rough stand-in for writing time. It ignores corners and the travel between signs.

**Sounds.** `n`, `t`, `s` (the three commonest consonants) are all cheap, which is right. The mismatches:

| Sign | Share [7] | Cost |
|---|---|---|
| `th` | 3.8% (/ð/ and /θ/ together) | two strokes, 459 |
| `z` | 2.8% | two strokes, 552 |
| `ɛ` | 3.2% | 703, three curves |
| `æ` | 2.3% | 781, a full tall circle |
| `eɪ` | 1.6% | two strokes, 1001 |
| `f` | 1.6% | 180 |
| `h` | 1.3% | 99, but detached high above the line |

Most /z/ sounds are at the ends of words [7], so letting the `-s` tick cover /z/ plurals would remove much of the cost of `z`.

**Blends that save nothing.** A blend is worth learning only if it beats writing its parts.

| Blend | Blend length | Parts length |
|---|---|---|
| `sl` | 1000 | 688 |
| `fr` | 701 | 521 |
| `ntr` | 869 | 758 |
| `tr` | 732 | 638 |
| `rt` | 673 | 638 |
| `nk` | 676 | 597 |
| `nd`, `mn`, `nm`, `ns` | about equal | about equal |

`tr`, `rt` and `nd` may still be quicker in the hand because they are smooth or avoid a join. Time them before changing them. There are no blends for `dr`, `fl` or `sp`.

**Word signs that are not brief.** `would`, `between`, `against`, `again`, `of course`, `forward`, `versus`, `info`, `would be` and `outscale` mostly spell the word out sign by sign, with 2 to 5 strokes each. `can` is `k` plus a dot, so it costs more than `k`.

### Vowels and voicing
- **Vowels** are full signs written in line, as in Gregg, but several are large or need two strokes (`ɑː`, `eɪ`, `oʊ`, `ʊ`, `aʊ`). Gregg keeps its commonest vowels to single circles and hooks [2].
- **Voicing** follows no single rule: `t`/`d` adds a hook, `f`/`v` changes size, `p`/`b` flips and moves the loop, `s`/`z` adds a crossing stroke, and `k`/`g` and `ch`/`j` use loosely related or unrelated shapes. A single rule halves what you must memorise.
- Related shapes are not always related sounds: `k` and `ch` are mirror images.

### Joining
- The font sets signs side by side, so it does not show how they join by hand.
- `p`, `b`, `ch`, `v`, `j` and `f` end at or near their left edge, so the pen has to travel back across the sign to continue.
- `h`, the dots, and the two-stroke signs (`th`, `z`, many blends and vowels) each force a lift.
- Several signs begin well above or below the others (`h`, `her`, `p`, `b`), which makes a flowing outline harder to keep on the line.

## 3. Suggested changes, in priority order

The test for each sign: could you still read it if it came out a bit too big, too small, tilted or rounded? Shapes should differ in kind (straight or curved, open or closed, crossed or not), not only in size, height or angle.

1. **Separate the signs you are likely to misread.** `what`/`was`; `he did`/`she did` (or drop these phrase signs and write the pronoun); `ks`/`kt`/`can`; `g`/`æ`; `hour`/`æ`; `-ade`/`has to`; `ns`/`-ness`.
   *Reason:* rough writing turns near lookalikes into identical signs. *Trade-off:* relearning, and clearer signs may take an extra mark.

2. **Stop using height to carry meaning.** Change `day`/`eɪ` and `without`/`th`, and do not solve any new clash by raising or shrinking a sign.
   *Reason:* height is hard to keep steady, especially on unlined paper. *Trade-off:* an extra tick or dot costs a pen lift.

3. **Watch the small details.** `mn`/`nm` (which of two lines is longer), the `-ed`/`t` and `n't`/`nt` size pairs, and tiny hooks and ticks. Write each ten times quickly, come back a day later and read them. Change the ones you miss. Do the same for `n`/`m` and `f`/`v`.
   *Reason:* your own error rate is better evidence than any rule. *Trade-off:* about half an hour of testing.

4. **Add `w` and `y`, and write down a cautious vowel rule** (for instance: drop only schwa; keep other vowels, and always write them in names and unfamiliar words).
   *Reason:* without them many words have no correct spelling. Keeping vowels helps you recover a badly drawn consonant. *Trade-off:* slower than dropping more vowels.

5. **Add a few brief forms for the commonest words** ("the", "and", "to", "of", "you", "that"), each with a clearly distinct shape. Do not use a standalone `-ed` or `-s` tick, which would differ from `t` or `s` only by size.
   *Reason:* the largest likely speed gain that need not cost clarity. *Trade-off:* a handful of signs to memorise, and simple unused shapes are scarce.

6. **Prefer separate signs to intricate blends.** Consider dropping `sl`, `fr`, `ntr`, `tr`, `rt` and `nk`, which take more ink than their parts and, apart from `nk`, rely on loops or curls that can close up.
   *Reason:* two simple signs are easier to read than one complex one. *Trade-off:* an extra pen lift or join.

**Not recommended for now:** cutting long word signs down to fragments, or redrawing signs around a single size-based voicing rule. The first leaves less to read from, and the second adds more distinctions that depend on size. A two-stroke `th` is also worth keeping if a one-stroke version would look like another sign.

## Sources

1. [Pitman shorthand, Wikipedia](https://en.wikipedia.org/wiki/Pitman_shorthand)
2. [Gregg shorthand, Wikipedia](https://en.wikipedia.org/wiki/Gregg_shorthand)
3. [Teeline shorthand, Wikipedia](https://en.wikipedia.org/wiki/Teeline_shorthand)
4. [Long Live Pitman's Shorthand: forming outlines](https://www.long-live-pitmans-shorthand.org.uk/theory-3-forming-outlines.htm)
5. [Long Live Pitman's Shorthand: strokes](https://www.long-live-pitmans-shorthand.org.uk/theory-1-strokes.htm)
6. [Gregg manual, German adaptation](https://greggshorthand.github.io/grmng002.html)
7. [Mines, Hanson and Shoup (1978), Frequency of occurrence of phonemes in conversational English, *Language and Speech* 21(3)](https://jontalle.web.engr.illinois.edu/Public/MinesHansonShoup-FreqOfEnglishPhonesConversation.78.pdf)
