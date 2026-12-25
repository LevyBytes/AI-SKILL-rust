# `clippy::mod_module_files` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.57.0.

Message: checks that module layout is consistent

## What it does

Checks that module layout uses only self named module files; bans `mod.rs` files.

## Why restrict this?

Having multiple module layout styles in a project can be confusing.

## Example

```text
src/
  stuff/
    stuff_files.rs
    mod.rs
  lib.rs
```

Use instead:

```text
src/
  stuff/
    stuff_files.rs
  stuff.rs
  lib.rs
```

Source: [`module_style.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/module_style.rs#L43).
