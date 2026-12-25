# `std::cmp::Eq` trait and its derive macro

## `Eq` trait

```rust
pub trait Eq: PartialEq<Self> + PointeeSized
```

`std::cmp::Eq`, also `core::cmp::Eq`. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Trait for comparisons corresponding to [equivalence relations](https://en.wikipedia.org/wiki/Equivalence_relation).

The primary difference to [`PartialEq`](partial-eq-trait/partial-eq-trait.md) is the additional requirement for reflexivity. A type
that implements [`PartialEq`](partial-eq-trait/partial-eq-trait.md) guarantees that for all `a`, `b` and `c`:

- symmetric: `a == b` implies `b == a`
- transitive: `a == b` and `b == c` implies `a == c`
- consistent: `a != b` if and only if `!(a == b)`

`Eq`, which builds on top of [`PartialEq`](partial-eq-trait/partial-eq-trait.md) also implies:

- reflexive: `a == a`

This property cannot be checked by the compiler, and therefore `Eq` is a trait without methods.

Violating this property is a logic error. The behavior resulting from a logic error is not
specified, but users of the trait must ensure that such logic errors do *not* result in
undefined behavior. This means that `unsafe` code **must not** rely on the correctness of these
methods.

Floating point types such as [`f32`](../primitive-types/float-types/f32-type.md) and [`f64`](../primitive-types/float-types/f64-type.md) implement only [`PartialEq`](partial-eq-trait/partial-eq-trait.md) but *not* `Eq`
because `NaN` != `NaN`.

### Derivable

This trait can be used with `#[derive]`. When `derive`d, because `Eq` has no extra methods, it
is only informing the compiler that this is an equivalence relation rather than a partial
equivalence relation. Note that the `derive` strategy requires all fields are `Eq`, which isn't
always desired.

### How can I implement `Eq`?

If you cannot use the `derive` strategy, specify that your type implements `Eq`, which has no
extra methods:

```rust
enum BookFormat {
    Paperback,
    Hardback,
    Ebook,
}

struct Book {
    isbn: i32,
    format: BookFormat,
}

impl PartialEq for Book {
    fn eq(&self, other: &Self) -> bool {
        self.isbn == other.isbn
    }
}

impl Eq for Book {}
```

## `Eq` derive macro

```rust
#[derive(Eq)]
```

`core::cmp::Eq`. Stable since 1.38.0.

Derive macro generating an impl of the trait `Eq`.
The behavior of this macro is described in detail [here](#derivable).

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L353).
