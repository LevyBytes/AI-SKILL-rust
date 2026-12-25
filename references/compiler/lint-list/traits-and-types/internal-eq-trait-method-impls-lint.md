# `internal_eq_trait_method_impls` lint (warn by default)

The `internal_eq_trait_method_impls` lint detects manual
implementations of `Eq::assert_receiver_is_total_eq`.

## Example

```rust
#[derive(PartialEq)]
pub struct Foo;

impl Eq for Foo {
    fn assert_receiver_is_total_eq(&self) {}
}
```

This will produce:

```text
warning: `Eq::assert_receiver_is_total_eq` should never be implemented by hand
 --> lint_example.rs:6:5
  |
6 |     fn assert_receiver_is_total_eq(&self) {}
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: this method was used to add checks to the `Eq` derive macro
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #152336 <https://github.com/rust-lang/rust/issues/152336>
  = note: `#[warn(internal_eq_trait_method_impls)]` (part of `#[warn(future_incompatible)]`) on by default
```

## Explanation

This method existed so that `#[derive(Eq)]` could check that all
fields of a type implement `Eq`. Other users were never supposed
to implement it and it was hidden from documentation.

Unfortunately, it was not explicitly marked as unstable and some
people have now mistakenly assumed they had to implement this method.

As the method is never called by the standard library, you can safely
remove any implementations of the method and just write `impl Eq for Foo {}`.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard
error in the future. See [issue #152336](https://github.com/rust-lang/rust/issues/152336) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#internal-eq-trait-method-impls).
