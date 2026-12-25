# `std::marker::Sized`, `MetaSized` and `PointeeSized` traits

## `Sized` trait

```rust
pub trait Sized: MetaSized
```

`std::marker::Sized`, also `core::marker::Sized`. Stable since 1.0.0.

Types with a constant size known at compile time.

All type parameters have an implicit bound of `Sized`. The special syntax
`?Sized` can be used to remove this bound if it's not appropriate.

```rust
# #![allow(dead_code)]
struct Foo<T>(T);
struct Bar<T: ?Sized>(T);

// struct FooUse(Foo<[i32]>); // error: Sized is not implemented for [i32]
struct BarUse(Bar<[i32]>); // OK
```

The one exception is the implicit `Self` type of a trait. A trait does not
have an implicit `Sized` bound as this is incompatible with [trait object](../../book/object-oriented-programming-features/using-trait-objects-to-abstract-over-shared.md)s
where, by definition, the trait needs to work with all possible implementors,
and thus could be any size.

Although Rust will let you bind `Sized` to a trait, you won't
be able to use it to form a trait object later:

```rust
# #![allow(unused_variables)]
trait Foo { }
trait Bar: Sized { }

struct Impl;
impl Foo for Impl { }
impl Bar for Impl { }

let x: &dyn Foo = &Impl;    // OK
// let y: &dyn Bar = &Impl; // error: the trait `Bar` cannot be made into an object
```

## `MetaSized` trait

```rust
pub trait MetaSized: PointeeSized
```

`std::marker::MetaSized`, also `core::marker::MetaSized`. Nightly-only: `sized_hierarchy`.

Types with a size that can be determined from pointer metadata.

## `PointeeSized` trait

```rust
pub trait PointeeSized
```

`std::marker::PointeeSized`, also `core::marker::PointeeSized`. Nightly-only: `sized_hierarchy`.

Types that may or may not have a size.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L158).
