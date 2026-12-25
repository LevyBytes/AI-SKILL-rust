# `clippy::non_canonical_partial_ord_impl` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.73.0.

Message: non-canonical implementation of `PartialOrd` on an `Ord` type

## What it does

Checks for non-canonical implementations of `PartialOrd` when `Ord` is already implemented.

## Why is this bad?

If both `PartialOrd` and `Ord` are implemented, they must agree. This is commonly done by
wrapping the result of `cmp` in `Some` for `partial_cmp`. Not doing this may silently
introduce an error upon refactoring.

## Known issues

Code that calls the `.into()` method instead will be flagged, despite `.into()` wrapping it
in `Some`.

## Example

```rust,no_run
# use std::cmp::Ordering;
#[derive(Eq, PartialEq)]
struct A(u32);

impl Ord for A {
    fn cmp(&self, other: &Self) -> Ordering {
        // ...
#       todo!();
    }
}

impl PartialOrd for A {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        // ...
#       todo!();
    }
}
```

Use instead:

```rust,no_run
# use std::cmp::Ordering;
#[derive(Eq, PartialEq)]
struct A(u32);

impl Ord for A {
    fn cmp(&self, other: &Self) -> Ordering {
        // ...
#       todo!();
    }
}

impl PartialOrd for A {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))   // or self.cmp(other).into()
    }
}
```

## Past names

- `clippy::incorrect_partial_ord_impl_on_ord_type`

Source: [`non_canonical_impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_canonical_impls.rs#L56).
