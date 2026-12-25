# `clippy::stable_sort_primitive` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.47.0.

Message: use of sort() when sort_unstable() is equivalent

## What it does

When sorting primitive values (integers, bools, chars, as well
as arrays, slices, and tuples of such items), it is typically better to
use an unstable sort than a stable sort.

## Why is this bad?

Typically, using a stable sort consumes more memory and cpu cycles.
Because values which compare equal are identical, preserving their
relative order (the guarantee that a stable sort provides) means
nothing, while the extra costs still apply.

## Known problems

As pointed out in
[issue #8241](https://github.com/rust-lang/rust-clippy/issues/8241),
a stable sort can instead be significantly faster for certain scenarios
(eg. when a sorted vector is extended with new data and resorted).

For more information and benchmarking results, please refer to the
issue linked above.

## Example

```rust,no_run
let mut vec = vec![2, 1, 3];
vec.sort();
```

Use instead:

```rust,no_run
let mut vec = vec![2, 1, 3];
vec.sort_unstable();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3717).
