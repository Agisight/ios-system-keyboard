# **Crimean Tatar (crh) native iOS keyboards.**

Crimean Tatar (*qırımtatar tili*) is a Turkic language. Its **primary modern
script is Latin**; a Russian-based **Cyrillic** script is also in wide use. Both
are provided here, Latin first.

Contributed by the **Ana-Yurt / Qırım.Online** Crimean Tatar language project.
These layouts match the shipping **Qalem** Crimean Tatar keyboard
(App Store / Google Play).

## Crimean Tatar iOS — Latin (primary)

`crh-3-rows.yaml` + `crh-longpress.yaml`.

The three letter rows are **11 / 11 / 9** and carry every Crimean Tatar letter:

```
q e r t y u ı o p ğ ü
a s d f g h j k l ş i
z ñ c v b n m ö ç
```

`w` and `x` are not in the Crimean Tatar alphabet, so they are not on the face:
`w` is long-press on `q`, `x` on `z`. The one extra letter `â` is long-press on
`a`. Casing follows Crimean Tatar orthography: `ı ↔ I` (dotless) and `i ↔ İ`
(dotted).

## Crimean Tatar iOS — Cyrillic

`crh-cyrl-3-rows.yaml` + `crh-cyrl-longpress.yaml`.

Crimean Tatar Cyrillic is the Russian letter set plus four digraphs. Here the
digraphs **гъ, къ, нъ, дж** are **dedicated primary keys** (one tap types both
characters), placed at the row ends:

```
й ц у к е н г ш з х гъ къ
ф ы в а п р о л д ж э нъ
я ч с м и т ь б ю дж
```

This keeps the familiar ЙЦУКЕН positions. Rare Russian letters move to
long-press: `ё` on `е`, `щ` on `ш`, `ъ` on `ь`.

## Notes

- Character frequencies behind the long-press ordering (13.2M Cyrillic / 12.1M
  Latin letter tokens) are in the companion repo
  `rf-keyboard-corpora` under `data/crh/AnaYurt/`.
- Native-speaker translations of the system key captions (space, return,
  search, go, send, done, next, route, …) are included as a `keyNames:` block
  in both `crh-3-rows.yaml` and `crh-cyrl-3-rows.yaml`.
