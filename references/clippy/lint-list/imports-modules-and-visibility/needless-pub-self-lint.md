# `clippy::needless_pub_self` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.72.0.

Message: checks for usage of `pub(self)` and `pub(in self)`.

## What it does

Checks for usage of `pub(self)` and `pub(in self)`.

## Why is this bad?

It's unnecessary, omitting the `pub` entirely will give the same results.

## Example

```rust,ignore
pub(self) type OptBox<T> = Option<Box<T>>;
```

Use instead:

```rust,ignore
type OptBox<T> = Option<Box<T>>;
```

Source: [`visibility.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/visibility.rs#L9).
