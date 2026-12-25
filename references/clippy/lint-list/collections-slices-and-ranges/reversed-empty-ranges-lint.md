# `clippy::reversed_empty_ranges` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.45.0.

Message: reversing the limits of range expressions, resulting in empty ranges

## What it does

Checks for range expressions `x..y` where both `x` and `y`
are constant and `x` is greater to `y`. Also triggers if `x` is equal to `y` when they are conditions to a `for` loop.

## Why is this bad?

Empty ranges yield no values so iterating them is a no-op.
Moreover, trying to use a reversed range to index a slice will panic at run-time.

## Example

```rust,no_run
fn main() {
    (10..=0).for_each(|x| println!("{}", x));

    let arr = [1, 2, 3, 4, 5];
    let sub = &arr[3..1];
}
```

Use instead:

```rust,no_run
fn main() {
    (0..=10).rev().for_each(|x| println!("{}", x));

    let arr = [1, 2, 3, 4, 5];
    let sub = &arr[1..3];
}
```

## Past names

- `clippy::reverse_range_loop`

Source: [`ranges.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ranges.rs#L141).
