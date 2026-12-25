# `std::ops::FnOnce` trait

```rust
#[must_use = "closures are lazy and do nothing unless called"]
pub trait FnOnce<Args: Tuple>
```

`std::ops::FnOnce`, also `core::ops::FnOnce`. Stable since 1.0.0; const is nightly-only: `const_trait_impl`.

The version of the call operator that takes a by-value receiver.

Instances of `FnOnce` can be called, but might not be callable multiple
times. Because of this, if the only thing known about a type is that it
implements `FnOnce`, it can only be called once.

`FnOnce` is implemented automatically by closures that might consume captured
variables, as well as all types that implement [`FnMut`](fn-mut-trait.md), e.g., (safe)
[function pointers](../../primitive-types/fn-type/fn-type.md) (since `FnOnce` is a supertrait of [`FnMut`](fn-mut-trait.md)).

Since both [`Fn`](fn-trait.md) and [`FnMut`](fn-mut-trait.md) are subtraits of `FnOnce`, any instance of
[`Fn`](fn-trait.md) or [`FnMut`](fn-mut-trait.md) can be used where a `FnOnce` is expected.

Use `FnOnce` as a bound when you want to accept a parameter of function-like
type and only need to call it once. If you need to call the parameter
repeatedly, use [`FnMut`](fn-mut-trait.md) as a bound; if you also need it to not mutate
state, use [`Fn`](fn-trait.md).

See the [chapter on closures in *The Rust Programming Language*](../../../book/functional-language-features-iterators/capturing-the-environment.md) for
some more information on this topic.

[The special syntax of `Fn` traits, such as `Fn(usize, bool) -> usize`](fn-trait.md).

## Examples

### Using a `FnOnce` parameter

```rust
fn consume_with_relish<F>(func: F)
    where F: FnOnce() -> String
{
    // `func` consumes its captured variables, so it cannot be run more
    // than once.
    println!("Consumed: {}", func());

    println!("Delicious!");

    // Attempting to invoke `func()` again will throw a `use of moved
    // value` error for `func`.
}

let x = String::from("x");
let consume_and_return_x = move || x;
consume_with_relish(consume_and_return_x);

// `consume_and_return_x` can no longer be invoked at this point
```

## `Output`

```rust
type Output
```

Required. Stable since 1.12.0; const is nightly-only: `const_trait_impl`.

The returned type after the call operator is used.

## `call_once`

```rust
extern "rust-call" fn call_once(self, args: Args) -> Self::Output
```

Required. Nightly-only: `fn_traits`; const is nightly-only: `const_trait_impl`.

Performs the call operation.

Source: [`function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/function.rs#L242).
