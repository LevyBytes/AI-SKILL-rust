# `clippy::useless_nonzero_new_unchecked` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.86.0.

Message: using `NonZero::new_unchecked()` in a `const` context

## What it does

Checks for `NonZero*::new_unchecked()` being used in a `const` context.

## Why is this bad?

Using `NonZero*::new_unchecked()` is an `unsafe` function and requires an `unsafe` context. When used in a
context evaluated at compilation time, `NonZero*::new().unwrap()` will provide the same result with identical
runtime performances while not requiring `unsafe`.

## Example

```rust,no_run
use std::num::NonZeroUsize;
const PLAYERS: NonZeroUsize = unsafe { NonZeroUsize::new_unchecked(3) };
```

Use instead:

```rust,no_run
use std::num::NonZeroUsize;
const PLAYERS: NonZeroUsize = NonZeroUsize::new(3).unwrap();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4827).
