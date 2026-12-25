# `clippy::inline_modules` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.97.0.

Message: checks that module layout does not use inline modules

## What it does

Checks that module layout does not use inline modules.
Inline test modules (anything annotated with `#[cfg(test)]`) are not linted.

## Why restrict this?

Having multiple module layout styles in a project can be confusing.

## Known problems

The lint currently doesn't lint inline modules whose parent module is annotated
with the `#[path]` attribute.

## Example

```rust,ignore
// in `src/lib.rs`
mod foo {
   /* module contents */
}
```

Use instead:

```rust,ignore
// in `src/lib.rs`
mod foo;
// in `src/foo.rs` (or `src/foo/mod.rs`)
/* module contents */
```

Source: [`module_style.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/module_style.rs#L11).
