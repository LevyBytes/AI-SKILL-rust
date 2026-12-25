# `self_constructor_from_outer_item` lint (warn by default)

The `self_constructor_from_outer_item` lint detects cases where the `Self` constructor
was silently allowed due to a bug in the resolver, and which may produce surprising
and unintended behavior.

Using a `Self` type alias from an outer item was never intended, but was silently allowed.
This is deprecated -- and is a hard error when the `Self` type alias references generics
that are not in scope.

## Example

```rust,compile_fail
#![deny(self_constructor_from_outer_item)]

struct S0(usize);

impl S0 {
    fn foo() {
        const C: S0 = Self(0);
        fn bar() -> S0 {
            Self(0)
        }
    }
}
```

This will produce:

```text
error: can't reference `Self` constructor from outer item
 --> lint_example.rs:8:23
  |
6 | impl S0 {
  | ------- the inner item doesn't inherit generics from this impl, so `Self` is invalid to reference
7 |     fn foo() {
8 |         const C: S0 = Self(0);
  |               -       ^^^^ help: replace `Self` with the actual type: `S0`
  |               |
  |               `Self` used in this inner item
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #124186 <https://github.com/rust-lang/rust/issues/124186>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(self_constructor_from_outer_item)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error: can't reference `Self` constructor from outer item
  --> lint_example.rs:10:13
   |
 6 | impl S0 {
   | ------- the inner item doesn't inherit generics from this impl, so `Self` is invalid to reference
...
 9 |         fn bar() -> S0 {
   |            --- `Self` used in this inner item
10 |             Self(0)
   |             ^^^^ help: replace `Self` with the actual type: `S0`
   |
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #124186 <https://github.com/rust-lang/rust/issues/124186>
```

## Explanation

The `Self` type alias should not be reachable because nested items are not associated with
the scope of the parameters from the parent item.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#self-constructor-from-outer-item).
