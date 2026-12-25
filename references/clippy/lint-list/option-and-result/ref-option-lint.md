# `clippy::ref_option` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.83.0.

Message: function signature uses `&Option<T>` instead of `Option<&T>`

## What it does

Warns when a function signature uses `&Option<T>` instead of `Option<&T>`.

## Why is this bad?

More flexibility, better memory optimization, and more idiomatic Rust code.

`&Option<T>` in a function signature breaks encapsulation because the caller must own T
and move it into an Option to call with it. When returned, the owner must internally store
it as `Option<T>` in order to return it.
At a lower level, `&Option<T>` points to memory with the `presence` bit flag plus the `T` value,
whereas `Option<&T>` is usually [optimized](../../../core/option/representation.md#representation)
to a single pointer, so it may be more optimal.

See this [YouTube video](https://www.youtube.com/watch?v=6c7pZYP_iIE) by
Logan Smith for an in-depth explanation of why this is important.

## Known problems

This lint recommends changing the function signatures, but it cannot
automatically change the function calls or the function implementations.

## Example

```rust,no_run
// caller uses  foo(&opt)
fn foo(a: &Option<String>) {}
# struct Unit {}
# impl Unit {
fn bar(&self) -> &Option<String> { &None }
# }
```

Use instead:

```rust,no_run
// caller should use  `foo1(opt.as_ref())`
fn foo1(a: Option<&String>) {}
// better yet, use string slice  `foo2(opt.as_deref())`
fn foo2(a: Option<&str>) {}
# struct Unit {}
# impl Unit {
fn bar(&self) -> Option<&String> { None }
# }
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L256).
