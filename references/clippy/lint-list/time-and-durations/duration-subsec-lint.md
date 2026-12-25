# `clippy::duration_subsec` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: checks for calculation of subsecond microseconds or milliseconds

## What it does

Checks for calculation of subsecond microseconds or milliseconds
from other `Duration` methods.

## Why is this bad?

It's more concise to call `Duration::subsec_micros()` or
`Duration::subsec_millis()` than to calculate them.

## Example

```rust,no_run
# use std::time::Duration;
# let duration = Duration::new(5, 0);
let micros = duration.subsec_nanos() / 1_000;
let millis = duration.subsec_nanos() / 1_000_000;
```

Use instead:

```rust,no_run
# use std::time::Duration;
# let duration = Duration::new(5, 0);
let micros = duration.subsec_micros();
let millis = duration.subsec_millis();
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L258).
