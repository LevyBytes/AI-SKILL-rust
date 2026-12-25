# `ungated_async_fn_track_caller` lint (warn by default)

The `ungated_async_fn_track_caller` lint warns when the
`#[track_caller]` attribute is used on an async function
without enabling the corresponding unstable feature flag.

## Example

```rust
#[track_caller]
async fn foo() {}
```

This will produce:

```text
warning: `#[track_caller]` on async functions is a no-op
 --> lint_example.rs:2:1
  |
2 | #[track_caller]
  | ^^^^^^^^^^^^^^^
3 | async fn foo() {}
  | ----------------- this function will not propagate the caller location
  |
  = note: see issue #110011 <https://github.com/rust-lang/rust/issues/110011> for more information
  = help: add `#![feature(async_fn_track_caller)]` to the crate attributes to enable
  = note: this compiler was built on 2026-11-25; consider upgrading it if it is out of date
  = note: `#[warn(ungated_async_fn_track_caller)]` on by default
```

## Explanation

The attribute must be used in conjunction with the
[`async_fn_track_caller` feature flag](../../../unstable-features/language-features/async-const-and-coroutines/async-const-and-coroutines-features.md). Otherwise, the `#[track_caller]`
annotation will function as a no-op.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ungated-async-fn-track-caller).
