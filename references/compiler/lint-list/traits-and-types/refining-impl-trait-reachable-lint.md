# `refining_impl_trait_reachable` lint (warn by default)

The `refining_impl_trait_reachable` lint detects `impl Trait` return
types in method signatures that are refined by a publically reachable
trait implementation, meaning the implementation adds information about
the return type that is not present in the trait.

## Example

```rust,compile_fail
#![deny(refining_impl_trait)]

use std::fmt::Display;

pub trait AsDisplay {
    fn as_display(&self) -> impl Display;
}

impl<'s> AsDisplay for &'s str {
    fn as_display(&self) -> Self {
        *self
    }
}

fn main() {
    // users can observe that the return type of
    // `<&str as AsDisplay>::as_display()` is `&str`.
    let _x: &str = "".as_display();
}
```

This will produce:

```text
error: impl trait in impl method signature does not match trait method signature
  --> lint_example.rs:10:29
   |
 6 |     fn as_display(&self) -> impl Display;
   |                             ------------ return type from trait method defined here
...
10 |     fn as_display(&self) -> Self {
   |                             ^^^^
   |
   = note: add `#[allow(refining_impl_trait)]` if it is intended for this to be part of the public API of this crate
   = note: we are soliciting feedback, see issue #121718 <https://github.com/rust-lang/rust/issues/121718> for more information
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(refining_impl_trait)]
   |         ^^^^^^^^^^^^^^^^^^^
   = note: `#[deny(refining_impl_trait_reachable)]` implied by `#[deny(refining_impl_trait)]`
help: replace the return type so that it matches the trait
   |
10 -     fn as_display(&self) -> Self {
10 +     fn as_display(&self) -> impl std::fmt::Display {
   |
```

## Explanation

Callers of methods for types where the implementation is known are
able to observe the types written in the impl signature. This may be
intended behavior, but may also lead to implementation details being
revealed unintentionally. In particular, it may pose a semver hazard
for authors of libraries who do not wish to make stronger guarantees
about the types than what is written in the trait signature.

`refining_impl_trait` is a lint group composed of two lints:

* `refining_impl_trait_reachable`, for refinements that are publically
  reachable outside a crate, and
* `refining_impl_trait_internal`, for refinements that are only visible
   within a crate.

We are seeking feedback on each of these lints; see issue
[#121718](https://github.com/rust-lang/rust/issues/121718) for more
information.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#refining-impl-trait-reachable).
