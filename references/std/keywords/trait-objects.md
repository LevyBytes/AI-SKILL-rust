# Keyword `trait`: trait objects

## Trait objects

A *trait object* is an opaque value of another type that implements a set of
traits. A trait object implements all specified traits as well as their
supertraits (if any).

The syntax is the following: `dyn BaseTrait + AutoTrait1 + ... AutoTraitN`.
Only one `BaseTrait` can be used so this will not compile:

```rust,compile_fail,E0225
trait A {}
trait B {}

let _: Box<dyn A + B>;
```

Neither will this, which is a syntax error:

```rust,compile_fail
trait A {}
trait B {}

let _: Box<dyn A + dyn B>;
```

On the other hand, this is correct:

```rust
trait A {}

let _: Box<dyn A + Send + Sync>;
```

The [Reference](../../language/type-system/types/trait-objects.md) has more information about trait objects,
their limitations and the differences between editions.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1765).
