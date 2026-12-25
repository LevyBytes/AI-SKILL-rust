# Cargo 1.97 (2026-07-09): Nightly only

- rustdoc-output-format: rebuild rustdoc json for different versions of a same crate
  [#16773](https://github.com/rust-lang/cargo/pull/16773)
  [#16968](https://github.com/rust-lang/cargo/pull/16968)
- `-Zscript`: Teach users how to pin edition
  [#16851](https://github.com/rust-lang/cargo/pull/16851)
- `-Zcargo-lints`: Add deny-by-default `text_direction_codepoint` lints
  [#16950](https://github.com/rust-lang/cargo/pull/16950)
- `-Zcargo-lints`: Prefer defined lint levels over default
  [#16879](https://github.com/rust-lang/cargo/pull/16879)
- `-Zcargo-lints`: `unused_dependencies` ignore rustc's
  `unused_crate_dependencies` lint status
  [#16877](https://github.com/rust-lang/cargo/pull/16877)
- `-Zcargo-lints`: Where possible, hint about misplaced deps
  [#16940](https://github.com/rust-lang/cargo/pull/16940)
- `-Zcargo-lints`: Ignore unused deps if also transitive
  [#16935](https://github.com/rust-lang/cargo/pull/16935)
- `-Zcargo-lints`: Log all ignored unused externs
  [#16920](https://github.com/rust-lang/cargo/pull/16920)
- `-Zcargo-lints`: Instrument lints for logging
  [#16972](https://github.com/rust-lang/cargo/pull/16972)
- `-Zcargo-lints`: Consolidate verify/run diagnostics passes
  [#16989](https://github.com/rust-lang/cargo/pull/16989)
- `-Zcargo-lints`: Track Cargo diagnostic warning/error count like is done for rustc
  [#16981](https://github.com/rust-lang/cargo/pull/16981)
- `-Zcargo-lints`: consolidate lints infrastructure to touch fewer files
  in preparation of a new "how to write a lint" guide
  [#16975](https://github.com/rust-lang/cargo/pull/16975)
  [#16976](https://github.com/rust-lang/cargo/pull/16976)
  [#16978](https://github.com/rust-lang/cargo/pull/16978)
- `-Zjson-target-spec`: rename incorrectly documented `target-spec-json` to `json-target-spec`
  [#16905](https://github.com/rust-lang/cargo/pull/16905)
- `-Zpublic-dependency`: Rebuild when toggling `-Zpublic-dependency` flag
  [#16965](https://github.com/rust-lang/cargo/pull/16965)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#nightly-only).
