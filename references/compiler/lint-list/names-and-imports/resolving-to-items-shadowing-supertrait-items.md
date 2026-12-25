# `resolving_to_items_shadowing_supertrait_items` lint (allowed by default)

The `resolving_to_items_shadowing_supertrait_items` lint detects when the
usage of an item that is provided by both a subtrait and supertrait
is shadowed, preferring the subtrait.

## Example

```rust,compile_fail
#![feature(supertrait_item_shadowing)]
#![deny(resolving_to_items_shadowing_supertrait_items)]

trait Upstream {
    fn hello(&self) {}
}
impl<T> Upstream for T {}

trait Downstream: Upstream {
    fn hello(&self) {}
}
impl<T> Downstream for T {}

struct MyType;
MyType.hello();
```

This will produce:

```text
error: trait item `hello` from `Downstream` shadows identically named item from supertrait
  --> lint_example.rs:16:8
   |
16 | MyType.hello();
   |        ^^^^^
   |
note: item from `Downstream` shadows a supertrait item
  --> lint_example.rs:11:5
   |
11 |     fn hello(&self) {}
   |     ^^^^^^^^^^^^^^^
note: item from `Upstream` is shadowed by a subtrait item
  --> lint_example.rs:6:5
   |
 6 |     fn hello(&self) {}
   |     ^^^^^^^^^^^^^^^
note: the lint level is defined here
  --> lint_example.rs:2:9
   |
 2 | #![deny(resolving_to_items_shadowing_supertrait_items)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

RFC 3624 specified a heuristic in which a supertrait item would be
shadowed by a subtrait item when ambiguity occurs during item
selection. In order to mitigate side-effects of this happening
silently, this lint detects these cases when users want to deny them
or fix the call sites.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#resolving-to-items-shadowing-supertrait-items).
