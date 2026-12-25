# `std::env::consts`: `EXE_SUFFIX` and `EXE_EXTENSION`

## `EXE_SUFFIX`

```rust
pub const EXE_SUFFIX: &str = os::EXE_SUFFIX;
```

`std::env::consts::EXE_SUFFIX`. Stable since 1.0.0.

Specifies the filename suffix, if any, used for executable binaries on this platform.
An example value may be: `".exe"`, or `".efi"`.

The possible values are identical to those of [`EXE_EXTENSION`](#exe_extension), but with the leading period included.

## `EXE_EXTENSION`

```rust
pub const EXE_EXTENSION: &str = os::EXE_EXTENSION;
```

`std::env::consts::EXE_EXTENSION`. Stable since 1.0.0.

Specifies the file extension, if any, used for executable binaries on this platform.
An example value may be: `"exe"`, or an empty string (`""`).

Full list of possible values

* `"bin"`
* `"exe"`
* `"efi"`
* `"js"`
* `"sgxs"`
* `"elf"`
* `"wasm"`
* `""` (an empty string)

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L1153).
