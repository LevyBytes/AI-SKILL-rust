# `std::default::Default` trait

`std::default::Default`, also `core::default::Default`.

```rust
pub trait Default: Sized
```

Stable since 1.0.0; const is nightly-only: `const_default`.

A trait for giving a type a useful default value.

Sometimes, you want to fall back to some kind of default value, and
don't particularly care what it is. This comes up often with `struct`s
that define a set of options:

```rust
# #[allow(dead_code)]
struct SomeOptions {
    foo: i32,
    bar: f32,
}
```

How can we define some default values? You can use `Default`:

```rust
# #[allow(dead_code)]
#[derive(Default)]
struct SomeOptions {
    foo: i32,
    bar: f32,
}

fn main() {
    let options: SomeOptions = Default::default();
}
```

Now, you get all of the default values. Rust implements `Default` for various primitive types.

If you want to override a particular option, but still retain the other defaults:

```rust
# #[allow(dead_code)]
# #[derive(Default)]
# struct SomeOptions {
#     foo: i32,
#     bar: f32,
# }
fn main() {
    let options = SomeOptions { foo: 42, ..Default::default() };
}
```

## Implementation for `AtomicPtr<T>`

```rust
impl<T> Default for AtomicPtr<T> {
    fn default() -> AtomicPtr<T>;
}
```

Stable since 1.0.0.

Creates a null `AtomicPtr<T>`.

## Implementation for `AtomicBool`

```rust
impl Default for AtomicBool {
    fn default() -> Self;
}
```

Stable since 1.0.0.

Creates an `AtomicBool` initialized to `false`.

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L107).
