# `clippy::iter_filter_is_some` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.77.0.

Message: filtering an iterator over `Option`s for `Some` can be achieved with `flatten`

## What it does

Checks for usage of `.filter(Option::is_some)` that may be replaced with a `.flatten()` call.
This lint will require additional changes to the follow-up calls as it affects the type.

## Why is this bad?

This pattern is often followed by manual unwrapping of the `Option`. The simplification
results in more readable and succinct code without the need for manual unwrapping.

## Example

```rust,no_run
vec![Some(1)].into_iter().filter(Option::is_some);

```

Use instead:

```rust,no_run
vec![Some(1)].into_iter().flatten();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1328).
