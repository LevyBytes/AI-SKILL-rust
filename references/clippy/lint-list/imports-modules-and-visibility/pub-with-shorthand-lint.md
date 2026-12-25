# `clippy::pub_with_shorthand` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: disallows usage of `pub(<loc>)`, without `in`

## What it does

Checks for usage of `pub(<loc>)` with `in`.

## Why restrict this?

Consistency. Use it or don't, just be consistent about it.

Also see the `pub_without_shorthand` lint for an alternative.

## Example

```rust,ignore
pub(super) type OptBox<T> = Option<Box<T>>;
```

Use instead:

```rust,ignore
pub(in super) type OptBox<T> = Option<Box<T>>;
```

Source: [`visibility.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/visibility.rs#L30).
