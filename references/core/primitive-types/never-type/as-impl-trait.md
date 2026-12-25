# Primitive type `never`: `!` as `impl Trait`

## `!` as `impl Trait`

When prototyping functions, one can use [`todo!`](../../macros/todo-macro.md) (which has type `!`) to make the incomplete
code type-check:

```rust
fn mrnjau() -> u32 {
    todo!() // `!` coerces to `u32`
}
```

However, even though `!` can coerce to any type, this does not always work with functions
returning `impl Trait`:

```rust,compile_fail,E0277
fn mjav() -> impl Iterator<Item = f32> {
    todo!()
}
```

```text
error[E0277]: `!` is not an iterator
 --> src/lib.rs:1:14
  |
1 | fn mjav() -> impl Iterator<Item = f32> {
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^ `!` is not an iterator
2 |     todo!()
  |     ------- return type was inferred to be `!` here
  |
  = help: the trait `Iterator` is not implemented for `!`
```

This is because `impl Trait` is not a concrete type, but rather a way to tell the compiler that
a function's return type is hidden, and the only thing which can be assumed about the hidden
type is that it implements `Trait`.

In this case, the hidden return type is inferred to be `!`, which does not implement
`Iterator`. One fix for this is to explicitly cast `!` to a type which implements the trait:

```rust
fn mjav() -> impl Iterator<Item = f32> {
    todo!() as std::iter::Empty<_>
}
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L286).
