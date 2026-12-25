# `clippy::unchecked_time_subtraction` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.67.0.

Message: finds unchecked subtraction involving 'Duration' or 'Instant'

## What it does

Lints subtraction between an `Instant` and a `Duration`, or between two `Duration` values.

## Why is this bad?

Unchecked subtraction could cause underflow on certain platforms, leading to
unintentional panics.

## Example

```rust,no_run
# use std::time::{Instant, Duration};
let time_passed = Instant::now() - Duration::from_secs(5);
let dur1 = Duration::from_secs(3);
let dur2 = Duration::from_secs(5);
let diff = dur1 - dur2;
```

Use instead:

```rust,no_run
# use std::time::{Instant, Duration};
let time_passed = Instant::now().checked_sub(Duration::from_secs(5));
let dur1 = Duration::from_secs(3);
let dur2 = Duration::from_secs(5);
let diff = dur1.checked_sub(dur2);
```

## Past names

- `clippy::unchecked_duration_subtraction`

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`time_subtraction.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/time_subtraction.rs#L44).
