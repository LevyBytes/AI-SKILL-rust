# `clippy::tuple_array_conversions` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.72.0.

Message: checks for tuple\<=>array conversions that are not done with `.into()`

## What it does

Checks for tuple<=>array conversions that are not done with `.into()`.

## Why is this bad?

It may be unnecessary complexity. `.into()` works for converting tuples<=> arrays of up to
12 elements and conveys the intent more clearly, while also leaving less room for hard to
spot bugs!

## Known issues

The suggested code may hide potential asymmetry in some cases. See
[#11085](https://github.com/rust-lang/rust-clippy/issues/11085) for more info.

## Example

```rust,ignore
let t1 = &[(1, 2), (3, 4)];
let v1: Vec<[u32; 2]> = t1.iter().map(|&(a, b)| [a, b]).collect();
```

Use instead:

```rust,ignore
let t1 = &[(1, 2), (3, 4)];
let v1: Vec<[u32; 2]> = t1.iter().map(|&t| t.into()).collect();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`tuple_array_conversions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/tuple_array_conversions.rs#L20).
