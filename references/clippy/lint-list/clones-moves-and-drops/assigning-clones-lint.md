# `clippy::assigning_clones` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.78.0.

Message: assigning the result of cloning may be inefficient

## What it does

Checks for code like `foo = bar.clone();`

## Why is this bad?

Custom `Clone::clone_from()` or `ToOwned::clone_into` implementations allow the objects
to share resources and therefore avoid allocations.

## Example

```rust
struct Thing;

impl Clone for Thing {
    fn clone(&self) -> Self { todo!() }
    fn clone_from(&mut self, other: &Self) { todo!() }
}

pub fn assign_to_ref(a: &mut Thing, b: Thing) {
    *a = b.clone();
}
```

Use instead:

```rust
struct Thing;

impl Clone for Thing {
    fn clone(&self) -> Self { todo!() }
    fn clone_from(&mut self, other: &Self) { todo!() }
}

pub fn assign_to_ref(a: &mut Thing, b: Thing) {
    a.clone_from(&b);
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`assigning_clones.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/assigning_clones.rs#L15).
