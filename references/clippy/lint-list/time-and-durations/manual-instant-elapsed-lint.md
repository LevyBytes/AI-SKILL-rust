# `clippy::manual_instant_elapsed` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.65.0.

Message: subtraction between `Instant::now()` and previous `Instant`

## What it does

Lints subtraction between `Instant::now()` and another `Instant`.

## Why is this bad?

It is easy to accidentally write `prev_instant - Instant::now()`, which will always be 0ns
as `Instant` subtraction saturates.

`prev_instant.elapsed()` also more clearly signals intention.

## Example

```rust,no_run
use std::time::Instant;
let prev_instant = Instant::now();
let duration = Instant::now() - prev_instant;
```

Use instead:

```rust,no_run
use std::time::Instant;
let prev_instant = Instant::now();
let duration = prev_instant.elapsed();
```

Source: [`time_subtraction.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/time_subtraction.rs#L16).
