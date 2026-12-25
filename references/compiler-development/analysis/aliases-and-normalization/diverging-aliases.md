# Diverging aliases

An alias is considered to "diverge" if its definition does not specify an underlying non-alias type to normalize to.
A concrete example of diverging aliases:

```rust
type Diverges = Diverges;

trait Trait {
    type DivergingAssoc;
}
impl Trait for () {
    type DivergingAssoc = <() as Trait>::DivergingAssoc;
}
```

In this example, both `Diverges` and `DivergingAssoc` are "trivial" cases of diverging type aliases where they have been defined as being equal to themselves.
There is no underlying type that `Diverges` can ever be normalized to.

We generally try to error when diverging aliases are defined, but this is entirely a "best effort" check.
In the previous example, the definitions are "simple enough" to be detected, and so errors are emitted.
However, in more complex cases, or cases where only some instantiations of generic parameters would result in a diverging alias, we don't emit an error:

```rust
trait Trait {
    type DivergingAssoc<U: Trait>;
}
impl<T: ?Sized> Trait for T {
    // This alias always diverges but we don't emit an error because
    // the compiler can't "see" that.
    type DivergingAssoc<U: Trait> = <U as Trait>::DivergingAssoc<U>;
}
```

Ultimately this means that we have no guarantee that aliases in the type system are non-diverging.
As aliases may only diverge for some specific generic arguments, it also means that we only know whether an alias diverges once it is fully concrete.
This means that codegen/const-evaluation also has to handle diverging aliases:

```rust
trait Trait {
    type Diverges<U: Trait>;
}
impl<T: ?Sized> Trait for T {
    type Diverges<U: Trait> = <U as Trait>::Diverges<U>;
}

fn foo<T: Trait>() {
    let a: T::Diverges<T>;
}

fn main() {
    foo::<()>();
}
```

In this example, we only encounter an error from the diverging alias during codegen of `foo::<()>`.
If the call to `foo` is removed, then no compilation error will be emitted.

Source: [`normalization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/normalization.md#diverging-aliases).
