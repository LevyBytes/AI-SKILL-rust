# `clippy::mem_replace_option_with_none` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.31.0.

Message: replacing an `Option` with `None` instead of `take()`

## What it does

Checks for `mem::replace()` on an `Option` with
`None`.

## Why is this bad?

`Option` already has the method `take()` for
taking its current value (Some(..) or None) and replacing it with
`None`.

## Example

```rust,no_run
use std::mem;

let mut an_option = Some(0);
let replaced = mem::replace(&mut an_option, None);
```

Is better expressed with:

```rust,no_run
let mut an_option = Some(0);
let taken = an_option.take();
```

Source: [`mem_replace.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mem_replace.rs#L16).
