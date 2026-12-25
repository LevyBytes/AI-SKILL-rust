# `Command`: its `Debug` output

```rust
impl Debug for Command {
    fn fmt(&self, f: &mut Formatter<'_>) -> Result;
}
```

Stable since 1.0.0.

Format the program and arguments of a Command for display. Any
non-utf8 data is lossily converted using the utf8 replacement
character.

The default format approximates a shell invocation of the program along with its
arguments. It does not include most of the other command properties. The output is not guaranteed to work
(e.g. due to lack of shell-escaping or differences in path resolution).
On some platforms you can use [the alternate syntax](../../../alloc/fmt/sign-alternate-form-and-zero-padding.md#sign0) to show more fields.

Note that the debug implementation is platform-specific.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1340).
