# `clippy::unnecessary_unwrap_unchecked` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.98.0.

Message: calling `unwrap_unchecked` on a function which has an `_unchecked` variant

## What it does

Checks for calls to `unwrap_unchecked` when an `_unchecked` variant of the function exists.

## Why is this bad?

Calling the non-unchecked variant may result in checking that is then discarded
if `unwrap_unchecked` is called directly afterwards, whereas the unchecked
variant most likely avoids performing the check completely.

## Known problems

The unchecked variant is only suggested if it's defined in the same `impl` block
as the non-unchecked one

## Example

```rust
let s = unsafe { std::str::from_utf8(&[]).unwrap_unchecked() };
```

Use instead:

```rust
let s = unsafe { std::str::from_utf8_unchecked(&[]) };
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4685).
