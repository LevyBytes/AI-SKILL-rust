# `test::test::Options` struct

```rust
pub struct Options {
    pub display_output: bool,
    pub panic_abort: bool,
}
```

`test::test::Options`, also `test::Options`. Nightly-only: `test`.

Options for the test run defined by the caller (instead of CLI arguments).
In case we want to add other options as well, just add them in this struct.

## `new`

```rust
pub fn new() -> Options
```

`impl Options`. Nightly-only: `test`.

## `display_output`

```rust
pub fn display_output(self, display_output: bool) -> Options
```

`impl Options`. Nightly-only: `test`.

## `panic_abort`

```rust
pub fn panic_abort(self, panic_abort: bool) -> Options
```

`impl Options`. Nightly-only: `test`.

## Trait implementations

```rust
impl Copy for Options
impl Clone for Options
impl Debug for Options
```

Source: [`options.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/options.rs#L65).
