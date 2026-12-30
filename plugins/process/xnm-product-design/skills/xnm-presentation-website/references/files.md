# The content file, the brand file and the bridge

`scripts/presentation_site.py example FOLDER` writes a complete example (invented). Change it, instead of beginning with an empty file.

Every text is a string, or one string for each language: `{"en": "...", "fr": "..."}`. Text is shown as it is written; HTML in it does nothing.

## What stands where
| View | Holds |
|---|---|
| Overview | Title as a promise, status, author, date, version, the prototype or picture; then the direction and the audience |
| Strategy | Problem and direction side by side, principles, measures as bars (today and target), what is not done |
| Use cases | The list: ID, name, goal, who, priority |
| One page for each use case | Goal, who, start, condition, end; the flow with its branches beside the prototype; then what is known, decisions, measures, open questions |
| Prototype | Every prototype at full size, with a start for each use case |
| What comes next | Steps with their result, sources |

One view is open at a time and has its own address (`#uc-box-01`), so a link leads straight to a use case. **Present** hides the menus: the right arrow goes through the steps, then to the next view; Escape leaves. In print every view is a section of its own.

## site.json
| Key | Meaning |
|---|---|
| `title`, `promise`, `status` | Headline, one sentence, and what kind of paper this is (draft, invented, confidential) |
| `languages` | Codes, the original first: `["fr", "en"]`. One entry: no switch |
| `labels` | Words of the page for each language: `{"fr": {"strategy": "Cap", ...}}`. English is built in; `check` lists what is missing |
| `author`, `date`, `version` | Shown on the overview and in the footer. The date is text, written as the language writes it |
| `hero` | `{"demo": {"prototype": ID, "go": PLACE}}`, or `video`, or `picture` |
| `strategy` | `problem`, `direction`, `audience`, `principles` (`title`, `text`), `measures` (`name`, `today`, `target`, `scale`, `unit`, `how`), `not` |
| `use_cases` | See below |
| `prototypes` | `id`, `name`, `note`, `file`, `kind` (`phone`, `tablet`, `desktop`, `wide`), `size` ([width, height], if another). `file` may be one for each language |
| `next` | `when`, `what`, `result` |
| `sources` | List of texts |

### A use case
| Key | Meaning |
|---|---|
| `id`, `name`, `goal` | `UC-BOX-01`; what the person does; what it is good for |
| `actor`, `priority`, `trigger`, `before`, `success` | Who, how important, what starts it, what must be true, when it is done |
| `insight`, `basis` | What is known, and `research`, `data`, `complaint` or `assumed` |
| `flow` | Steps: `by` (`person` or `system`), `text`, and `go`: the place in the prototype that shows this step |
| `otherwise` | `when`, `then`, and `at`: the number of the step it leaves from. Without `at` it can happen at any time |
| `decisions` | `choice`, `why`, `instead` |
| `measures`, `open` | Lists of texts |
| `demo`, `video`, `picture` | `{"prototype": ID, "go": PLACE}` · `{"name", "file", "poster", "captions", "transcript"}` · `{"file", "alt"}` |

## brand.json
| Key | Meaning |
|---|---|
| `name` | Name of the company or team, used where no logo is |
| `logo`, `logo_on_band` | Files beside brand.json: for the light header, and for the dark band and the footer. SVG or PNG |
| `copyright`, `notice` | `© 2026 Name`; a line such as "Confidential" |
| `colours` | `accent`, `ink`, `paper`, `band`, `on_band` as `#rrggbb`. Take them from the design system of the team |
| `font`, `font_files` | A font family, and files with `family`, `file`, `weight` that the team may pass on. None: the fonts of the device |
| `radius` | Corner radius in pixels |

The layout is the same for everybody; only this file changes the look. Keep one for each brand and choose with `--brand`.

## The bridge
The page and a prototype talk by message. A prototype without the bridge still works; it only does not follow the steps. Put this into the prototype and give it a function `go(place)` that shows a place, and `say(lang)` if it has its texts in several languages:

```js
let at = 'start';
function shown(place) { at = place; parent.postMessage({at: place}, '*'); }        // call it at the end of go()
addEventListener('message', e => {
  const m = e.data || {};
  if (m.lang) say(m.lang);
  if (m.go && m.go !== at) go(m.go);
});
addEventListener('keydown', e => {
  if (/^(Arrow(Left|Right)|Page(Up|Down)|Escape)$/.test(e.key)) parent.postMessage({key: e.key}, '*');
});
if (location.hash === '#embed' || document.documentElement.hasAttribute('data-embed')) { /* hide your own title and menus */ }
```

- Unknown places are ignored, never an error.
- A place can carry a variant after a colon, `warning:small`; the prototype reads it.
- Everything is in the prototype's one file: styles, scripts, pictures, 3D library. A frame opened from a disk cannot fetch.
- A frame exists only while its view is open, so ten use cases do not run ten animations.
- Animation respects `prefers-reduced-motion`. Sound starts only after a press.

## Before the meeting
Open the page on the computer of the meeting, without network. Go through it once with the arrow keys. Check both languages, the date and the version. Keep the one-file version and a recording as a reserve.
