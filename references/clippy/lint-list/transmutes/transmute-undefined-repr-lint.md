# `clippy::transmute_undefined_repr` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.60.0.

Message: transmute to or from a type with an undefined representation

## What it does

Checks for transmutes between types which do not have a representation defined relative to
each other.

## Why is this bad?

The results of such a transmute are not defined.

## Known problems

This lint has had multiple problems in the past and was moved to `nursery`. See issue
[#8496](https://github.com/rust-lang/rust-clippy/issues/8496) for more details.

## Example

```rust,no_run
struct Foo<T>(u32, T);
let _ = unsafe { core::mem::transmute::<Foo<u32>, Foo<i32>>(Foo(0u32, 0u32)) };
```

Use instead:

```rust,no_run
#[repr(C)]
struct Foo<T>(u32, T);
let _ = unsafe { core::mem::transmute::<Foo<u32>, Foo<i32>>(Foo(0u32, 0u32)) };
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L321).
