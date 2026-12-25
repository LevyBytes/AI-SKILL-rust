# `clippy::trait_duplication_in_bounds` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.47.0.

Message: check if the same trait bounds are specified more than once during a generic declaration

## What it does

Checks for cases where generics or trait objects are being used and multiple
syntax specifications for trait bounds are used simultaneously.

## Why is this bad?

Duplicate bounds makes the code
less readable than specifying them only once.

## Example

```rust,no_run
fn func<T: Clone + Default>(arg: T) where T: Clone + Default {}
```

Use instead:

```rust,no_run
# mod hidden {
fn func<T: Clone + Default>(arg: T) {}
# }

// or

fn func<T>(arg: T) where T: Clone + Default {}
```

```rust,no_run
fn foo<T: Default + Default>(bar: T) {}
```

Use instead:

```rust,no_run
fn foo<T: Default>(bar: T) {}
```

```rust,no_run
fn foo<T>(bar: T) where T: Default + Default {}
```

Use instead:

```rust,no_run
fn foo<T>(bar: T) where T: Default {}
```

Source: [`trait_bounds.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/trait_bounds.rs#L20).
