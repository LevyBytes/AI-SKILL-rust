# New keywords: `dyn`, `async`, `await` and `try`

[Minimum Rust version: 1.27](https://img.shields.io/badge/Minimum%20Rust%20Version-1.27-brightgreen.svg)

## Summary

- `dyn` is a [strict keyword](../../language/lexical-structure/strict-keywords.md#strict-keywords), in 2015 it is a [weak keyword](../../language/lexical-structure/weak-keywords.md#weak-keywords).
- `async` and `await` are [strict keywords](../../language/lexical-structure/strict-keywords.md#strict-keywords).
- `try` is a [reserved keyword](../../language/lexical-structure/reserved-keywords.md#reserved-keywords).

## Motivation

### `dyn Trait` for trait objects

The `dyn Trait` feature is the new syntax for using trait objects. In short:

* `Box<Trait>` becomes `Box<dyn Trait>`
* `&Trait` and `&mut Trait` become `&dyn Trait` and `&mut dyn Trait`

And so on. In code:

```rust
trait Trait {}

impl Trait for i32 {}

// old
fn function1() -> Box<Trait> {
# unimplemented!()
}

// new
fn function2() -> Box<dyn Trait> {
# unimplemented!()
}
```

That's it!

#### Why?

Using just the trait name for trait objects turned out to be a bad decision.
The current syntax is often ambiguous and confusing, even to veterans,
and favors a feature that is not more frequently used than its alternatives,
is sometimes slower, and often cannot be used at all when its alternatives can.

Furthermore, with `impl Trait` arriving, "`impl Trait` vs `dyn Trait`" is much
more symmetric, and therefore a bit nicer, than "`impl Trait` vs `Trait`".
`impl Trait` is explained [here](../../by-example/traits/impl-trait-as-an-argument-type.md).

In the new edition, you should therefore prefer `dyn Trait` to just `Trait`
where you need a trait object.

### `async` and `await`

These keywords are reserved to implement the async-await feature of Rust, which was ultimately [released to stable in 1.39.0](https://blog.rust-lang.org/2019/11/07/Async-await-stable.html).

### `try` keyword

The `try` keyword is reserved for use in `try` blocks, which have not (as of this writing) been stabilized ([tracking issue](https://github.com/rust-lang/rust/issues/31436))

Source: [`new-keywords`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2018/new-keywords.html).
