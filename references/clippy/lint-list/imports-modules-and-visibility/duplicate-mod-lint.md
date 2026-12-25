# `clippy::duplicate_mod` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.63.0.

Message: file loaded as module multiple times

## What it does

Checks for files that are included as modules multiple times.

## Why is this bad?

Loading a file as a module more than once causes it to be compiled
multiple times, taking longer and putting duplicate content into the
module tree.

## Example

```rust,ignore
// lib.rs
mod a;
mod b;
```

```rust,ignore
// a.rs
#[path = "./b.rs"]
mod b;
```

Use instead:

```rust,ignore
// lib.rs
mod a;
mod b;
```

```rust,ignore
// a.rs
use crate::b;
```

Source: [`duplicate_mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/duplicate_mod.rs#L10).
