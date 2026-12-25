# `std::os::unix::process::CommandExt`: `uid`, `gid` and `groups`

## `uid`

```rust
fn uid(&mut self, id: u32) -> &mut Command
```

Required. Stable since 1.0.0.

Sets the child process's user ID. This translates to a
`setuid` call in the child process. Failure in the `setuid`
call will cause the spawn to fail.

### Notes

This will also trigger a call to `setgroups(0, NULL)` in the child
process if no groups have been specified.
This removes supplementary groups that might have given the child
unwanted permissions.

## `gid`

```rust
fn gid(&mut self, id: u32) -> &mut Command
```

Required. Stable since 1.0.0.

Similar to `uid`, but sets the group ID of the child process. This has
the same semantics as the `uid` field.

## `groups`

```rust
fn groups(&mut self, groups: &[u32]) -> &mut Command
```

Required. Nightly-only: `setgroups`.

Sets the supplementary group IDs for the calling process. Translates to
a `setgroups` call in the child process.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L48).
