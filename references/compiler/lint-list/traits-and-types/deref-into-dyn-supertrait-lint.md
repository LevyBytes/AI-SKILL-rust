# `deref_into_dyn_supertrait` lint (allowed by default)

The `deref_into_dyn_supertrait` lint is emitted whenever there is a `Deref` implementation
for `dyn SubTrait` with a `dyn SuperTrait` type as the `Output` type.

These implementations are "shadowed" by trait upcasting (stabilized since
1.86.0). The `deref` functions is no longer called implicitly, which might
change behavior compared to previous rustc versions.

## Example

```rust,compile_fail
#![deny(deref_into_dyn_supertrait)]
#![allow(dead_code)]

use core::ops::Deref;

trait A {}
trait B: A {}
impl<'a> Deref for dyn 'a + B {
    type Target = dyn A;
    fn deref(&self) -> &Self::Target {
        todo!()
    }
}

fn take_a(_: &dyn A) { }

fn take_b(b: &dyn B) {
    take_a(b);
}
```

This will produce:

```text
error: this `Deref` implementation is covered by an implicit supertrait coercion
  --> lint_example.rs:9:1
   |
 9 | impl<'a> Deref for dyn 'a + B {
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ `dyn B` implements `Deref<Target = dyn A>` which conflicts with supertrait `A`
10 |     type Target = dyn A;
   |     ----------- target type is a supertrait of `dyn B`
   |
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(deref_into_dyn_supertrait)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

The trait upcasting coercion added a new coercion rule, taking priority over certain other
coercion rules, which causes some behavior change compared to older `rustc` versions.

`deref` can be still called explicitly, it just isn't called as part of a deref coercion
(since trait upcasting coercion takes priority).

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#deref-into-dyn-supertrait).
