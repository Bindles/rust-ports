# Next 20 JavaScript packages to port (wave 4)

Planned on 2026-12-17. This is the planning list for the JavaScript ecosystem; none of these crates is built or published yet.

## Rule

Port a package only when its crate name is available on crates.io. If the name is taken, do not build a crate now: keep it in the decision list for the owner. When an npm name is taken or unsuitable as a crate name, use a nearby free crate name (for example `decimal-js`, `ipaddr-js`, `jsdiff`, `fuse-js`). Every crate name below was checked against the crates.io API and returned 404 (available). Weekly download counts came from the npm registry.

## Selected 20 (all crate names available)

| # | npm package | npm weekly downloads | Crate | Scope for the Rust core | Upstream |
|---|-------------|---------------------|-------|-------------------------|----------|
| 1 | `lodash` | 162M | `lodash` | Utility core for collections, objects, strings and functions; focused helpers, not a 1:1 clone of every helper. | [lodash/lodash](https://github.com/lodash/lodash) |
| 2 | `minimatch` | 1.005B | `minimatch` | Glob matching: braces, extglobs, character classes, negation and options such as dot and nocase. | [isaacs/minimatch](https://github.com/isaacs/minimatch) |
| 3 | `iconv-lite` | 470M | `iconv-lite` | Character encoding conversion core: UTF-8/UTF-16, single-byte codepages, tables and replacement behaviour over byte slices. | [ashtuchkin/iconv-lite](https://github.com/ashtuchkin/iconv-lite) |
| 4 | `js-yaml` | 353M | `js-yaml` | YAML parse and serialize core: safe schema, anchors and aliases, block and flow collections, errors with positions. | [nodeca/js-yaml](https://github.com/nodeca/js-yaml) |
| 5 | `parse5` | 276M | `parse5` | HTML5 tokenizer, tree builder and serializer core: tolerant parsing, implied tags, fragments and source locations. | [inikulin/parse5](https://github.com/inikulin/parse5) |
| 6 | `ipaddr.js` | 238M | `ipaddr-js` | IPv4/IPv6 parsing, validation, CIDR ranges, subnet and supernet checks, special-range classification. | [whitequark/ipaddr.js](https://github.com/whitequark/ipaddr.js) |
| 7 | `fast-json-stable-stringify` | 216M | `fast-json-stable-stringify` | Deterministic JSON serialization with sorted keys, custom comparators, cycles and replacers. | [epoberezkin/fast-json-stable-stringify](https://github.com/epoberezkin/fast-json-stable-stringify) |
| 8 | `diff` | 215M | `jsdiff` | Text diff and patch core: line, word and character diffs, unified patches and apply. | [kpdecker/jsdiff](https://github.com/kpdecker/jsdiff) |
| 9 | `decimal.js` | 159M | `decimal-js` | Arbitrary-precision decimal arithmetic: parse, compare, round, basic operations and formatting with configurable precision. | [MikeMcl/decimal.js](https://github.com/MikeMcl/decimal.js) |
| 10 | `date-fns` | 117M | `date-fns` | Date utility core: parse, format, add and subtract, start and end of unit, difference and time zones over a plain date type. | [date-fns/date-fns](https://github.com/date-fns/date-fns) |
| 11 | `immer` | 97M | `immer` | Immutable update core: draft-style updates, structural sharing and patch generation and application. | [immerjs/immer](https://github.com/immerjs/immer) |
| 12 | `p-queue` | 65M | `p-queue` | Promise queue core: concurrency limits, priorities, timeouts, pause and resume, and idle draining over async tasks. | [sindresorhus/p-queue](https://github.com/sindresorhus/p-queue) |
| 13 | `highlight.js` | 61M | `highlight-js` | Syntax highlighting core: language definitions, scope tokens, auto-detection and HTML and plaintext renderers. | [highlightjs/highlight.js](https://github.com/highlightjs/highlight.js) |
| 14 | `linkify-it` | 55M | `linkify-it` | URL and email detection: schema prefixes, fuzzy links, TLDs and match ranges for linkification. | [markdown-it/linkify-it](https://github.com/markdown-it/linkify-it) |
| 15 | `libphonenumber-js` | 50M | `libphonenumber-js` | Phone parsing and formatting core: country calling codes, national and international formats, validation and as-you-type helpers. | [catamphetamine/libphonenumber-js](https://github.com/catamphetamine/libphonenumber-js) |
| 16 | `fast-xml-parser` | 47M | `fast-xml-parser` | XML parse and build core: validation, attributes, text nodes, entities, ordered output and builder options. | [NaturalIntelligence/fast-xml-parser](https://github.com/NaturalIntelligence/fast-xml-parser) |
| 17 | `cheerio` | 33M | `cheerio` | HTML selector and query core: CSS selectors, traversal, attributes, text and HTML mutation over parse5-shaped trees. | [cheeriojs/cheerio](https://github.com/cheeriojs/cheerio) |
| 18 | `fuse.js` | 22M | `fuse-js` | Fuzzy search: bitap-style matching, weights, thresholds, keys and ranked results as a small index and search core. | [krisk/Fuse](https://github.com/krisk/Fuse) |
| 19 | `papaparse` | 19M | `papaparse` | CSV parse and unparse: delimiter detection, quotes, headers, row iteration, worker-free core and errors. | [mholt/PapaParse](https://github.com/mholt/PapaParse) |
| 20 | `tinycolor2` | 16M | `tinycolor2` | Colour parse, convert and manipulate: hex, rgb, hsl, hsv and names, alpha, mixing, lightness and contrast helpers. | [bgrins/TinyColor](https://github.com/bgrins/TinyColor) |

Licences: MIT for all selected packages except `minimatch` (BlueOak-1.0.0). Confirm the upstream licence and API surface before each port starts.

## Available but left for a later wave

These crate names are free, but the package is either already covered in shape or too large for a focused core crate:

- `nunjucks` (template engine), `lunr` (search index), `picomatch` (overlaps `minimatch`), `chrono-node` (natural-language dates), `mathjs` (expression engine), `simple-statistics` (statistics).
- `ajv`: JSON Schema validation is already covered in shape by the existing `jsonschema` port.

## Taken names - decision list for the owner

Do not build these until the owner decides. Existing crates with these names block publication:

`qs`, `path-to-regexp`, `turndown`, `classnames`, `handlebars`, `chalk`, `jsonwebtoken`, `dayjs`, `axios` (yanked), `nanoid`, `postcss`, `pug`, `ejs`, `chokidar`, `yargs`, `minimist`, `qrcode`, `bottleneck`, `marked`, `validator`, `dotenv`, `slugify`, `zod`, `json5`, `jsonpath-plus`, `commander`, `pino` (parked).

## Next steps

For each of the selected 20: confirm the crate name is still free, build a focused workspace crate with tests and a doctest, write the README, guide and how-and-why post, publish the source archive, create the standalone repository, and add the map, docs index and blog index entries, following the same pattern as the 20 Rails ports in [TOP20.md](TOP20.md).
