# `clippy::transmutes_expressible_as_ptr_casts` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.47.0.

Message: transmutes that could be a pointer cast

## What it does

Checks for transmutes that could be a pointer cast.

## Why is this bad?

Readability. The code tricks people into thinking that
something complex is going on.

## Example

```rust,no_run
# let p: *const [i32] = &[];
unsafe { std::mem::transmute::<*const [i32], *const [u16]>(p) };
```

Use instead:

```rust,no_run
# let p: *const [i32] = &[];
p as *const [u16];
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L350).
