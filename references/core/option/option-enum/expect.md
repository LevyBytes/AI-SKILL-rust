# `Option`: `expect`

```rust
pub const fn expect(self, msg: &str) -> T
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.83.0.

Returns the contained [`Some`](option-enum.md) value, consuming the `self` value.

## Panics

Panics if the value is a [`None`](option-enum.md) with a custom panic message provided by
`msg`.

## Examples

```rust
let x = Some("value");
assert_eq!(x.expect("fruits are healthy"), "value");
```

```rust,should_panic
let x: Option<&str> = None;
x.expect("fruits are healthy"); // panics with `fruits are healthy`
```

## Recommended Message Style

We recommend that `expect` messages are used to describe the reason you
_expect_ the `Option` should be `Some`.

```rust,should_panic
# let slice: &[u8] = &[];
let item = slice.get(0)
    .expect("slice should not be empty");
```

**Hint**: If you're having trouble remembering how to phrase expect
error messages remember to focus on the word "should" as in "env
variable should be set by blah" or "the given binary should be available
and executable by the current user".

For more detail on expect message styles and the reasoning behind our
recommendation please refer to the section on ["Common Message
Styles"](../../../std/error/common-message-styles.md#common-message-styles) in the [`std::error`](../../../std/error/error-module-and-error-handling-in-rust.md) module docs.

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L968).
