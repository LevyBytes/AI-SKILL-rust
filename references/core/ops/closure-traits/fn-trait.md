# `std::ops::Fn` trait

```rust
#[must_use = "closures are lazy and do nothing unless called"]
pub trait Fn<Args: Tuple>: FnMut<Args>
```

`std::ops::Fn`, also `core::ops::Fn`. Stable since 1.0.0; const is nightly-only: `const_trait_impl`.

The version of the call operator that takes an immutable receiver.

Instances of `Fn` can be called repeatedly without mutating state.

*This trait (`Fn`) is not to be confused with [function pointers](../../primitive-types/fn-type/fn-type.md)
(`fn`).*

`Fn` is implemented automatically by closures which only take immutable
references to captured variables or don't capture anything at all, as well
as (safe) [function pointers](../../primitive-types/fn-type/fn-type.md) (with some caveats, see their documentation
for more details). Additionally, for any type `F` that implements `Fn`, `&F`
implements `Fn`, too.

Since both [`FnMut`](fn-mut-trait.md) and [`FnOnce`](fn-once-trait.md) are supertraits of `Fn`, any
instance of `Fn` can be used as a parameter where a [`FnMut`](fn-mut-trait.md) or [`FnOnce`](fn-once-trait.md)
is expected.

Use `Fn` as a bound when you want to accept a parameter of function-like
type and need to call it repeatedly and without mutating state (e.g., when
calling it concurrently). If you do not need such strict requirements, use
[`FnMut`](fn-mut-trait.md) or [`FnOnce`](fn-once-trait.md) as bounds.

See the [chapter on closures in *The Rust Programming Language*](../../../book/functional-language-features-iterators/capturing-the-environment.md) for
some more information on this topic.

Also of note is the special syntax for `Fn` traits (e.g.
`Fn(usize, bool) -> usize`). Those interested in the technical details of
this can refer to [the relevant section in the *Rustonomicon*](../../../unsafe-rust/ownership/lifetimes/the-lifetime-problem-in-a-closure-bound.md).

## Examples

### Calling a closure

```rust
let square = |x| x * x;
assert_eq!(square(5), 25);
```

### Using a `Fn` parameter

```rust
fn call_with_one<F>(func: F) -> usize
    where F: Fn(usize) -> usize {
    func(1)
}

let double = |x| x * 2;
assert_eq!(call_with_one(double), 2);
```

## `call`

```rust
extern "rust-call" fn call(&self, args: Args) -> Self::Output
```

Required. Nightly-only: `fn_traits`; const is nightly-only: `const_trait_impl`.

Performs the call operation.

Source: [`function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/function.rs#L76).
