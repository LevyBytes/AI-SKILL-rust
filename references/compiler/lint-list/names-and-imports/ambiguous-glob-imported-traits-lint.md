# `ambiguous_glob_imported_traits` lint (warn by default)

The `ambiguous_glob_imported_traits` lint reports uses of traits that are
imported ambiguously via glob imports. Previously, this was not enforced
due to a bug in rustc.

## Example

```rust,compile_fail
#![deny(ambiguous_glob_imported_traits)]
mod m1 {
   pub trait Foo {
       fn method1(&self) {}
   }
   impl Foo for u8 {}
}
mod m2 {
    pub trait Foo {
        fn method2(&self) {}
    }
    impl Foo for u8 {}
}

mod m3{
    pub struct Foo;
}

fn trait_and_trait() {
    use m1::*;
    use m2::*;
    0u8.method1();
    0u8.method2();
}

fn trait_and_non_trait(){
    use m1::*;
    use m3::*;
    0u8.method1();
}
```

This will produce:

```text
error: use of ambiguously glob imported trait `Foo`
  --> lint_example.rs:23:9
   |
21 |     use m1::*;
   |         -- `Foo` imported ambiguously here
22 |     use m2::*;
23 |     0u8.method1();
   |         ^^^^^^^
   |
   = help: import `Foo` explicitly
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #152822 <https://github.com/rust-lang/rust/issues/152822>
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(ambiguous_glob_imported_traits)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error: use of ambiguously glob imported trait `Foo`
  --> lint_example.rs:30:9
   |
28 |     use m1::*;
   |         -- `Foo` imported ambiguously here
29 |     use m3::*;
30 |     0u8.method1();
   |         ^^^^^^^
   |
   = help: import `Foo` explicitly
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #152822 <https://github.com/rust-lang/rust/issues/152822>
```

## Explanation

Glob imports can bring multiple items with the same name into scope, creating an ambiguity
that name resolution has to resolve somehow. This lint reports two different situations
where that happens:

When two or more traits with the same name are glob imported (as in `trait_and_trait`),
one of them becomes the "primary" trait, while the others are shadowed. Methods from
the primary trait (e.g. `method1`) still resolve, but methods from the shadowed trait
(e.g. `method2`) become inaccessible. Ideally none of the ambiguous traits would be
usable at all, but this is allowed for backwards compatibility (for now).

When a trait and a non-trait item with the same name are both glob imported (as in
`trait_and_non_trait`), the trait is currently recovered from the ambiguity and treated
as in scope, specifically so that this lint can still be reported; method resolution is
therefore not affected today. This is only possible because the ambiguity is a lint and
not a hard error. Once it becomes one, the trait will no longer be placed into scope.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a
hard error in the future.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ambiguous-glob-imported-traits).
