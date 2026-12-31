# Other scripts

Take the languages from the project; there is no list here. For each script look at one real screen, with the language set in the code (`lang`), because it decides letters, breaks and hyphens.

| Script | Look at |
|---|---|
| Letters with marks above and below (Vietnamese, many Latin languages) | **Stacked capitals need far more than the usual title:** from the top of U+1EA8 to the foot of g it is 1.1 to 1.35 of the size in six faces measured. Lines closer than that touch when such letters meet; a box that cuts takes the upper mark, and U+1EA8 then reads as U+00C2, another letter. No cutting box around titles; room above the first line; less only after the real words were seen. Letters with a horn (U+01AF, U+01A0) touch their neighbour when set tight |
| Chinese, Japanese, Korean | about one pixel larger or line 1.6 to 1.8, at most about 40 letters in a line; no slanted letters; fewer weights; where a line may break; which country's forms |
| Arabic, Hebrew | the page is mirrored, numbers and Latin names are not; no letter spacing in Arabic; line about 1.6; Arabic often looks smaller beside Latin of the same size |
| Thai, Lao, Khmer, Indic scripts | tall marks: line 1.5 and more, also in buttons; words without spaces break by dictionary |
| Long words (German, Finnish) | the longest real word in the narrowest place |

**One hierarchy, several scripts.** Capitals, slant, wide spacing and thin weights do not exist everywhere: a role that stands out only by one of them is lost there. Let size, weight and room carry it. Where a script needs its own size or line height, the role stays and gets a value for this script.

**Mixed in one line:** match the scripts by eye, usually by the height of the small letters or the body of the signs; numbers from one font; the replacement named for each script.

**The font is there?** See that every sign comes from the wanted font: Vietnamese U+1EB5, U+1ED9, U+1EEE, U+0111, also U+00DF, U+0142, U+015F. Boxes, or single letters that look foreign, mean it is not.

A library for translation may hand over, for each language: script, direction, longest text for each place, fallback wanted. Take it if it comes; without it ask for the three longest texts. Nothing is translated here.

Sources: Vietnamese: D. Truong, Vietnamese Typography, https://www.vietnamesetypography.com/design-challenges/. Japanese: W3C, Requirements for Japanese Text Layout, 2.4.2: a gap between lines of half to one letter, near one for lines over 35 letters. The rest is Judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
