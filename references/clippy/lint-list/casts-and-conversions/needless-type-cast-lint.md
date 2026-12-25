# `clippy::needless_type_cast` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.94.0.

Message: binding defined with one type but always cast to another

## What it does

Checks for bindings (constants, statics, or let bindings) that are defined
with one numeric type but are consistently cast to a different type in all usages.

## Why is this bad?

If a binding is always cast to a different type when used, it would be clearer
and more efficient to define it with the target type from the start.

## Example

```rust,no_run
const SIZE: u16 = 15;
let arr: [u8; SIZE as usize] = [0; SIZE as usize];
```

Use instead:

```rust,no_run
const SIZE: usize = 15;
let arr: [u8; SIZE] = [0; SIZE];
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L673).
