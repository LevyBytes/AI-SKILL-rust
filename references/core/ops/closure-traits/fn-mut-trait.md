# `std::ops::FnMut` trait

```rust
#[must_use = "closures are lazy and do nothing unless called"]
pub trait FnMut<Args: Tuple>: FnOnce<Args>
```

`std::ops::FnMut`, also `core::ops::FnMut`. Stable since 1.0.0; const is nightly-only: `const_trait_impl`.

The version of the call operator that takes a mutable receiver.

Instances of `FnMut` can be called repeatedly and may mutate state.

`FnMut` is implemented automatically by closures which take mutable
references to captured variables, as well as all types that implement
[`Fn`](fn-trait.md), e.g., (safe) [function pointers](../../primitive-types/fn-type/fn-type.md) (since `FnMut` is a supertrait of
[`Fn`](fn-trait.md)). Additionally, for any type `F` that implements `FnMut`, `&mut F`
implements `FnMut`, too.

Since [`FnOnce`](fn-once-trait.md) is a supertrait of `FnMut`, any instance of `FnMut` can be
used where a [`FnOnce`](fn-once-trait.md) is expected, and since [`Fn`](fn-trait.md) is a subtrait of
`FnMut`, any instance of [`Fn`](fn-trait.md) can be used where `FnMut` is expected.

Use `FnMut` as a bound when you want to accept a parameter of function-like
type and need to call it repeatedly, while allowing it to mutate state.
If you don't want the parameter to mutate state, use [`Fn`](fn-trait.md) as a
bound; if you don't need to call it repeatedly, use [`FnOnce`](fn-once-trait.md).

See the [chapter on closures in *The Rust Programming Language*](../../../book/functional-language-features-iterators/capturing-the-environment.md) for
some more information on this topic.

[The special syntax of `Fn` traits, such as `Fn(usize, bool) -> usize`](fn-trait.md).

## Examples

### Calling a mutably capturing closure

```rust
let mut x = 5;
{
    let mut square_x = || x *= x;
    square_x();
}
assert_eq!(x, 25);
```

### Using a `FnMut` parameter

```rust
fn do_twice<F>(mut func: F)
    where F: FnMut()
{
    func();
    func();
}

let mut x: usize = 1;
{
    let add_two_to_x = || x += 2;
    do_twice(add_two_to_x);
}

assert_eq!(x, 5);
```

## `call_mut`

```rust
extern "rust-call" fn call_mut(&mut self, args: Args) -> Self::Output
```

Required. Nightly-only: `fn_traits`; const is nightly-only: `const_trait_impl`.

Performs the call operation.

Source: [`function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/function.rs#L163).
