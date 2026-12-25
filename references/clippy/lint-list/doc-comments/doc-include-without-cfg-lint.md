# `clippy::doc_include_without_cfg` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.85.0.

Message: check if files included in documentation are behind `cfg(doc)`

## What it does

Checks if included files in doc comments are included only for `cfg(doc)`.

## Why restrict this?

These files are not useful for compilation but will still be included.
Also, if any of these non-source code file is updated, it will trigger a
recompilation.

## Known problems

Excluding this will currently result in the file being left out if
the item's docs are inlined from another crate. This may be fixed in a
future version of rustdoc.

## Example

```rust,ignore
#![doc = include_str!("some_file.md")]
```

Use instead:

```rust,no_run
#![cfg_attr(doc, doc = include_str!("some_file.md"))]
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L101).
