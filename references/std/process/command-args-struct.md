# `std::process::CommandArgs` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct CommandArgs<'a> { /* private fields */ }
```

`std::process::CommandArgs`. Stable since 1.57.0.

An iterator over the command arguments.

This struct is created by [`Command::get_args`](command-struct/get-program-and-get-args.md#get_args). See its documentation for
more.

## Trait implementations

```rust
impl<'a> Debug for CommandArgs<'a>
impl<'a> Iterator for CommandArgs<'a>
impl<'a> ExactSizeIterator for CommandArgs<'a>
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1379).
