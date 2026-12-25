# Skipped well-formedness checks: early normalization and trait objects

## When we don't fully do well-formedness checking

Well-formedness checking is not a coherent "stage" of type checking.
There are many areas where well-formedness checking is performed, and some areas where we skip over well-formedness checking due to limitations in what kinds of analysis we can currently perform.
Ideally, we would never skip or defer well-formedness checking.

## We (sometimes) need normalization

There are places where normalization of an Item happens before its Terms have gone through well-formedness checking.
This is considered problematic as doing so allows some terms to [bypass term well-formedness checking entirely](https://github.com/rust-lang/rust/issues/100041).

## Trait objects

We do not require the where clauses of trait objects to be well-formed when determining if that trait object is well-formed.
These where clauses are proven when coercing into a trait object, but this remains a hole in well-formedness checking.

As an example, the following will compile because we don't have a point where we're constructing the trait object from a concrete type:

```rust,ignore
trait Trait
where
    for<'a> [u8]: Sized {}

fn foo(_: &dyn Trait) {}
---
// This doesn't end up being generated, because it happens within a trait object.
[u8]: Sized
```

The above should not compile because `[u8]: Sized`, but this won't be checked until actual use:

```rust
trait Trait
where
    for<'a> [u8]: Sized {}

fn foo(_: &dyn Trait) {}

// We still need to specify the bound here, otherwise `[u8]: Sized` _is_
// checked as an obligation.
impl Trait for u8 where for<'a> [u8]: Sized {}

fn main() {
    // No matter what we do, this boundary between concrete type and trait
    // object will produce the obligation `[u8]: Sized`, which will fail when
    // handed over to the trait solver.
    let object: Box<dyn Trait> = Box::new(42u8);
    foo(&object);
}
```

This exception does not apply to Const Generic Arguments in trait objects:

```rust,ignore
trait Trait<const N: usize> {}
fn foo<const B: bool>(_: &dyn Trait<B>) {}
---
const N: usize
const B: bool
N = B // Substitution
const B: usize + bool
```

The above doesn't compile, unlike the previous example we gave.
We're doing _some_ well-formedness checking here when it comes to the const generic arguments.

Source: [`well-formed`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/analysis/well-formed.md#when-we-dont-fully-do-well-formedness-checking).
