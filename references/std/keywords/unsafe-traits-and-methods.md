# Keyword `unsafe`: unsafe traits versus unsafe methods in traits

## Unsafe traits

Some traits may be unsafe to implement. Using the [`unsafe`](unsafe-keyword-and-abilities.md) keyword in
front of the trait's declaration is used to mark this:

```rust
unsafe trait UnsafeTrait {}

unsafe impl UnsafeTrait for i32 {}
```

## `unsafe` and traits

The interactions of `unsafe` and traits can be surprising, so let us contrast the
two combinations of safe `fn` in `unsafe trait` and `unsafe fn` in safe trait using two
examples:

```rust
/// # Safety
///
/// `make_even` must return an even number.
unsafe trait MakeEven {
    fn make_even(&self) -> i32;
}

// SAFETY: Our `make_even` always returns something even.
unsafe impl MakeEven for i32 {
    fn make_even(&self) -> i32 {
        self << 1
    }
}

fn use_make_even(x: impl MakeEven) {
    if x.make_even() % 2 == 1 {
        // SAFETY: this can never happen, because all `MakeEven` implementations
        // ensure that `make_even` returns something even.
        unsafe { std::hint::unreachable_unchecked() };
    }
}
```

Note how the safety contract of the trait is upheld by the implementation, and is itself used to
uphold the safety contract of the unsafe function `unreachable_unchecked` called by
`use_make_even`. `make_even` itself is a safe function because its *callers* do not have to
worry about any contract, only the *implementation* of `MakeEven` is required to uphold a
certain contract. `use_make_even` is safe because it can use the promise made by `MakeEven`
implementations to uphold the safety contract of the `unsafe fn unreachable_unchecked` it calls.

It is also possible to have `unsafe fn` in a regular safe `trait`:

The full example is in [unsafe-traits-and-methods-example.rs](../../../assets/std/unsafe-traits-and-methods-example.rs), 56 lines.

This time, `use_indexable` is safe because it uses a run-time check to discharge the safety
contract of `idx_unchecked`. Implementing `Indexable` is safe because when writing
`idx_unchecked`, we don't have to worry: our *callers* need to discharge a proof obligation
(like `use_indexable` does), but the *implementation* of `get_unchecked` has no proof obligation
to contend with. Of course, the implementation may choose to call other unsafe operations, and
then it needs an `unsafe` *block* to indicate it discharged the proof obligations of its
callees. For that purpose it can make use of the contract that all its callers must uphold --
the fact that `idx < LEN`.

Note that unlike normal `unsafe fn`, an `unsafe fn` in a trait implementation does not get to
just pick an arbitrary safety contract! It *has* to use the safety contract defined by the trait
(or one with weaker preconditions).

Formally speaking, an `unsafe fn` in a trait is a function with *preconditions* that go beyond
those encoded by the argument types (such as `idx < LEN`), whereas an `unsafe trait` can declare
that some of its functions have *postconditions* that go beyond those encoded in the return type
(such as returning an even integer). If a trait needs a function with both extra precondition
and extra postcondition, then it needs an `unsafe fn` in an `unsafe trait`.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1765).
