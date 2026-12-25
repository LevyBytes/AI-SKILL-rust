# `Result`: `expect`

```rust
pub fn expect(self, msg: &str) -> T
where
    E: Debug,
```

`impl<T, E> Result<T, E>`. Stable since 1.4.0.

Returns the contained [`Ok`](result-enum.md) value, consuming the `self` value.

Because this function may panic, its use is generally discouraged.
Instead, prefer to use pattern matching and handle the [`Err`](result-enum.md)
case explicitly, or call [`unwrap_or`](unwrap-with-a-default.md#unwrap_or), [`unwrap_or_else`](unwrap-with-a-default.md#unwrap_or_else), or
[`unwrap_or_default`](unwrap-with-a-default.md#unwrap_or_default).

## Panics

Panics if the value is an [`Err`](result-enum.md), with a panic message including the
passed message, and the content of the [`Err`](result-enum.md).

## Examples

```rust,should_panic
let x: Result<u32, &str> = Err("emergency failure");
x.expect("Testing expect"); // panics with `Testing expect: emergency failure`
```

## Recommended Message Style

We recommend that `expect` messages are used to describe the reason you
_expect_ the `Result` should be `Ok`.

```rust,should_panic
let path = std::env::var("IMPORTANT_PATH")
    .expect("env variable `IMPORTANT_PATH` should be set by `wrapper_script.sh`");
```

**Hint**: If you're having trouble remembering how to phrase expect
error messages remember to focus on the word "should" as in "env
variable should be set by blah" or "the given binary should be available
and executable by the current user".

For more detail on expect message styles and the reasoning behind our recommendation please
refer to the section on ["Common Message
Styles"](../../../std/error/common-message-styles.md#common-message-styles) in the
[`std::error`](../../../std/error/error-module-and-error-handling-in-rust.md) module docs.

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1178).
