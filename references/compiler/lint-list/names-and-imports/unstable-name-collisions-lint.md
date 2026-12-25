# `unstable_name_collisions` lint (warn by default)

The `unstable_name_collisions` lint detects that you have used a name
that the standard library plans to add in the future.

## Example

```rust
trait MyIterator : Iterator {
    // is_partitioned is an unstable method that already exists on the Iterator trait
    fn is_partitioned<P>(self, predicate: P) -> bool
    where
        Self: Sized,
        P: FnMut(Self::Item) -> bool,
    {true}
}

impl<T: ?Sized> MyIterator for T where T: Iterator { }

let x = vec![1, 2, 3];
let _ = x.iter().is_partitioned(|_| true);
```

This will produce:

```text
warning: a method with this name may be added to the standard library in the future
  --> lint_example.rs:14:18
   |
14 | let _ = x.iter().is_partitioned(|_| true);
   |                  ^^^^^^^^^^^^^^
   |
   = help: call with fully qualified syntax `MyIterator::is_partitioned(...)` to keep using the current method
   = warning: once this associated item is added to the standard library, the ambiguity may cause an error or change in behavior!
   = note: for more information, see issue #48919 <https://github.com/rust-lang/rust/issues/48919>
   = note: `#[warn(unstable_name_collisions)]` (part of `#[warn(future_incompatible)]`) on by default
help: add `#![feature(iter_is_partitioned)]` to the crate attributes to enable `is_partitioned`
   |
 1 + #![feature(iter_is_partitioned)]
   |
```

## Explanation

When new methods are added to traits in the standard library, they are
usually added in an "unstable" form which is only available on the
[nightly channel](../../../book/appendix/stability-without-stagnation.md) with a [`feature` attribute](../../../unstable-features/the-unstable-book.md). If there is any
preexisting code which extends a trait to have a method with the same
name, then the names will collide. In the future, when the method is
stabilized, this will cause an error due to the ambiguity. This lint
is an early-warning to let you know that there may be a collision in
the future. This can be avoided by adding type annotations to
disambiguate which trait method you intend to call, such as
`MyIterator::is_partitioned(my_iter, my_predicate)` or renaming or removing the method.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unstable-name-collisions).
