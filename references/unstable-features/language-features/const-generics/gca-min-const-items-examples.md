# `gca_min_const_items` language feature: Examples

```rust
#![allow(incomplete_features)]
#![feature(gca_min_const_items)]

trait Bar {
    #[rustc_always_gca]
    const VAL: usize;
    #[rustc_always_gca]
    const VAL2: usize;
}

struct Baz;

impl Bar for Baz {
    const VAL: usize = core::gca!(2);
    const VAL2: usize = core::gca!(const { Self::VAL * 2 });
}

struct Foo<B: Bar> {
    arr1: [usize; core::gca!(B::VAL)],
    arr2: [usize; core::gca!(B::VAL2)],
}
```

Note that with [generic_const_exprs](generic-const-exprs-feature.md) the same example would look as follows:

```rust
#![allow(incomplete_features)]
#![feature(generic_const_exprs)]

trait Bar {
    const VAL: usize;
    const VAL2: usize;
}

struct Baz;

impl Bar for Baz {
    const VAL: usize = 2;
    const VAL2: usize = const { Self::VAL * 2 };
}

struct Foo<B: Bar>
where
    [(); B::VAL]:,
    [(); B::VAL2]:,
{
    arr1: [usize; B::VAL],
    arr2: [usize; B::VAL2],
}
```

Use of const functions is allowed:

```rust
#![allow(incomplete_features)]
#![feature(gca_min_const_items)]

const VAL: usize = 1;

const fn inc(val: usize) -> usize {
    val + 1
}

const INC: usize = core::gca!(const { inc(VAL) });

const ARR: [usize; INC] = [0; INC];
```

Source: [`gca-min-const-items`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/gca-min-const-items.html).
