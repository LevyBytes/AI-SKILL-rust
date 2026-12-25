# `clippy::duration_suboptimal_units` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.95.0.

Message: constructing a `Duration` using a smaller unit when a larger unit would be more readable

## What it does

Checks for instances where a `std::time::Duration` is constructed using a smaller time unit
when the value could be expressed more clearly using a larger unit.

For literal values that would convert to 10 or fewer of the larger unit,
this lint does not apply.

## Why is this bad?

Using a smaller unit for a duration that is evenly divisible by a larger unit reduces
readability. Readers have to mentally convert values, which can be error-prone and makes
the code less clear.

## Example

```rust
use std::time::Duration;

let dur = Duration::from_millis(50_000);
let dur = Duration::from_secs(1800);
let dur = Duration::from_mins(10 * 60);
```

Use instead:

```rust
use std::time::Duration;

let dur = Duration::from_secs(50);
let dur = Duration::from_mins(30);
let dur = Duration::from_hours(10);
```

Source: [`duration_suboptimal_units.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/duration_suboptimal_units.rs#L16).
