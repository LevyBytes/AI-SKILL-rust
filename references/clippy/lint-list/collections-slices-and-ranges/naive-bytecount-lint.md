# `clippy::naive_bytecount` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: use of naive `<slice>.filter(|&x| x == y).count()` to count byte values

## What it does

Checks for naive byte counts

## Why is this bad?

The [`bytecount`](https://crates.io/crates/bytecount)
crate has methods to count your bytes faster, especially for large slices.

## Known problems

If you have predominantly small slices, the
`bytecount::count(..)` method may actually be slower. However, if you can
ensure that less than 2³²-1 matches arise, the `naive_count_32(..)` can be
faster in those cases.

## Example

```rust,no_run
# let vec = vec![1_u8];
let count = vec.iter().filter(|x| **x == 0u8).count();
```

Use instead:

```rust,ignore
# let vec = vec![1_u8];
let count = bytecount::count(&vec, 0u8);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2553).
