# `unused_associated_type_bounds` lint (warn by default)

The `unused_associated_type_bounds` lint is emitted when an
associated type bound is added to a trait object, but the associated
type has a `where Self: Sized` bound, and is thus unavailable on the
trait object anyway.

## Example

```rust
trait Foo {
    type Bar where Self: Sized;
}
type Mop = dyn Foo<Bar = ()>;
```

This will produce:

```text
warning: unnecessary associated type bound for dyn-incompatible associated type
 --> lint_example.rs:5:20
  |
5 | type Mop = dyn Foo<Bar = ()>;
  |                    ^^^^^^^^ help: remove this bound
  |
  = note: this associated type has a `where Self: Sized` bound, and while the associated type can be specified, it cannot be used because trait objects are never `Sized`
  = note: `#[warn(unused_associated_type_bounds)]` on by default
```

## Explanation

Just like methods with `Self: Sized` bounds are unavailable on trait
objects, associated types can be removed from the trait object.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-associated-type-bounds).
