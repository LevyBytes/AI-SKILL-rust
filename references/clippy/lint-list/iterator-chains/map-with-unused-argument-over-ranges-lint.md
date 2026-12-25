# `clippy::map_with_unused_argument_over_ranges` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.84.0.

Message: map of a trivial closure (not dependent on parameter) over a range

## What it does

Checks for `Iterator::map` over ranges without using the parameter which
could be more clearly expressed using `std::iter::repeat(...).take(...)`
or `std::iter::repeat_n`.

## Why is this bad?

It expresses the intent more clearly to `take` the correct number of times
from a generating function than to apply a closure to each number in a
range only to discard them.

## Example

```rust,no_run
let random_numbers : Vec<_> = (0..10).map(|_| { 3 + 1 }).collect();
```

Use instead:

```rust,no_run
let f : Vec<_> = std::iter::repeat( 3 + 1 ).take(10).collect();
```

## Known Issues

This lint may suggest replacing a `Map<Range>` with a `Take<RepeatWith>`.
The former implements some traits that the latter does not, such as
`DoubleEndedIterator`.

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2483).
