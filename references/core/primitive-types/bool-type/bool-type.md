# Primitive type `bool`: values, operators and casts to integers

Primitive type `bool`.

Stable since 1.0.0.

The boolean type.

The `bool` represents a value, which could only be either [`true`](../../../std/keywords/true-and-false.md) or [`false`](../../../std/keywords/true-and-false.md). If you cast
a `bool` into an integer, [`true`](../../../std/keywords/true-and-false.md) will be 1 and [`false`](../../../std/keywords/true-and-false.md) will be 0.

## Basic usage

`bool` implements various traits, such as [`BitAnd`](../../ops/bitwise-operators/bit-and-trait.md), [`BitOr`](../../ops/bitwise-operators/bit-or-trait.md), [`Not`](../../ops/bitwise-operators/not-trait.md#not), etc.,
which allow us to perform boolean operations using `&`, `|` and `!`.

[`if`](../../../std/keywords/if-keyword.md) requires a `bool` value as its conditional. [`assert!`](../../macros/assert-macro.md), which is an
important macro in testing, checks whether an expression is [`true`](../../../std/keywords/true-and-false.md) and panics
if it isn't.

```rust
let bool_val = true & false | false;
assert!(!bool_val);
```

## Examples

A trivial example of the usage of `bool`:

```rust
let praise_the_borrow_checker = true;

// using the `if` conditional
if praise_the_borrow_checker {
    println!("oh, yeah!");
} else {
    println!("what?!!");
}

// ... or, a match pattern
match praise_the_borrow_checker {
    true => println!("keep praising!"),
    false => println!("you should praise!"),
}
```

Also, since `bool` implements the [`Copy`](../../marker/copy-trait/copy-trait.md) trait, we don't
have to worry about the move semantics (just like the integer and float primitives).

Now an example of `bool` cast to integer type:

```rust
assert_eq!(true as i32, 1);
assert_eq!(false as i32, 0);
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L61).
