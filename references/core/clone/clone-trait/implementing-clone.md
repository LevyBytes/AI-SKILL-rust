# `Clone`: implementing it by hand

## How can I implement `Clone`?

Types that are [`Copy`](../../marker/copy-trait/copy-trait.md) should have a trivial implementation of `Clone`. More formally:
if `T: Copy`, `x: T`, and `y: &T`, then `let x = y.clone();` is equivalent to `let x = *y;`.
Manual implementations should be careful to uphold this invariant; however, unsafe code
must not rely on it to ensure memory safety.

An example is a generic struct holding a function pointer. In this case, the
implementation of `Clone` cannot be `derive`d, but can be implemented as:

```rust
struct Generate<T>(fn() -> T);

impl<T> Copy for Generate<T> {}

impl<T> Clone for Generate<T> {
    fn clone(&self) -> Self {
        *self
    }
}
```

If we `derive`:

```rust
#[derive(Copy, Clone)]
struct Generate<T>(fn() -> T);
```

the auto-derived implementations will have unnecessary `T: Copy` and `T: Clone` bounds:

```rust
# struct Generate<T>(fn() -> T);

// Automatically derived
impl<T: Copy> Copy for Generate<T> { }

// Automatically derived
impl<T: Clone> Clone for Generate<T> {
    fn clone(&self) -> Generate<T> {
        Generate(Clone::clone(&self.0))
    }
}
```

The bounds are unnecessary because clearly the function itself should be
copy- and cloneable even if its return type is not:

```rust,compile_fail,E0599
#[derive(Copy, Clone)]
struct Generate<T>(fn() -> T);

struct NotCloneable;

fn generate_not_cloneable() -> NotCloneable {
    NotCloneable
}

Generate(generate_not_cloneable).clone(); // error: trait bounds were not satisfied
// Note: With the manual implementations the above line will compile.
```

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L194).
