# `clippy::ref_option_ref` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.49.0.

Message: use `Option<&T>` instead of `&Option<&T>`

## What it does

Checks for usage of `&Option<&T>`.

## Why is this bad?

Since `&` is Copy, it's useless to have a
reference on `Option<&T>`.

## Known problems

It may be irrelevant to use this lint on
public API code as it will make a breaking change to apply it.

## Example

```rust,ignore
let x: &Option<&u32> = &Some(&0u32);
```

Use instead:

```rust,ignore
let x: Option<&u32> = Some(&0u32);
```

Source: [`ref_option_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ref_option_ref.rs#L9).
