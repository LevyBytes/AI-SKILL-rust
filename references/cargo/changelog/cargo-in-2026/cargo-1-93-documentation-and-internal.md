# Cargo 1.93 (2026-01-22): docs and internal changes

## Documentation

- Move `compile-time-deps` out of Stabilized section
  [#16211](https://github.com/rust-lang/cargo/pull/16211)
- Rename `DEP_NAME_KEY` to `DEP_LINKS_KEY` to make the association of the
  `package.links` field clearer
  [#16205](https://github.com/rust-lang/cargo/pull/16205)
- Clarify `cargo yank` only affects Cargo's dependency resolution,
  not crate availability
  [#16274](https://github.com/rust-lang/cargo/pull/16274)
- In build performance guide, when suggesting alt dev profile, link to related issue.
  [#16275](https://github.com/rust-lang/cargo/pull/16275)
- cargo-metadata: document the `"host-tuple"` literal is also supported for `-filter-platform`.
  [#16312](https://github.com/rust-lang/cargo/pull/16312)
- contrib: Link out to rustc diagnostic style guide
  [#16216](https://github.com/rust-lang/cargo/pull/16216)
- resolver: fix compile errors in pseudocode
  [#16333](https://github.com/rust-lang/cargo/pull/16333)

## Internal

- Make disabling locking on NFS mounts explicit
  [#16177](https://github.com/rust-lang/cargo/pull/16177)
- Extract ConfigValue and config schemas to their own separate modules
  [#16222](https://github.com/rust-lang/cargo/pull/16222)
  [#16195](https://github.com/rust-lang/cargo/pull/16195)
- Embed deserialize validation logic in `ProgressConfig`
  [#16194](https://github.com/rust-lang/cargo/pull/16194)
- Separate Cargo timings data collection and presentation
  [#16282](https://github.com/rust-lang/cargo/pull/16282)
- cargo-util-schemas: add into_value utility function for inheritableField
  [#16234](https://github.com/rust-lang/cargo/pull/16234)
- ci: Add a typos/spellcheck CI job
  [#16122](https://github.com/rust-lang/cargo/pull/16122)
- ci: Run clippy CI on more targets
  [#16340](https://github.com/rust-lang/cargo/pull/16340)
- mdman: Fix mdman to not incorrectly strip `<p>` tags
  [#16158](https://github.com/rust-lang/cargo/pull/16158)
  [#16172](https://github.com/rust-lang/cargo/pull/16172)
- test: re-enable Windows reserved name test since not flaky anymore
  [#16287](https://github.com/rust-lang/cargo/pull/16287)
- test: Remove legacy tmpdir support
  [#16342](https://github.com/rust-lang/cargo/pull/16342)
- Update to mdbook 0.5.
  [#16292](https://github.com/rust-lang/cargo/pull/16292)
- Update dependencies.
  [#16137](https://github.com/rust-lang/cargo/pull/16137)
  [#16140](https://github.com/rust-lang/cargo/pull/16140)
  [#16178](https://github.com/rust-lang/cargo/pull/16178)
  [#16186](https://github.com/rust-lang/cargo/pull/16186)
  [#16190](https://github.com/rust-lang/cargo/pull/16190)
  [#16200](https://github.com/rust-lang/cargo/pull/16200)
  [#16224](https://github.com/rust-lang/cargo/pull/16224)
  [#16316](https://github.com/rust-lang/cargo/pull/16316)
  [#16318](https://github.com/rust-lang/cargo/pull/16318)

Source: [`CHANGELOG`](https://doc.rust-lang.org/1.100.1/cargo/CHANGELOG.html#documentation).
