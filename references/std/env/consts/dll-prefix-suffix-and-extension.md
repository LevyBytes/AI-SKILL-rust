# `std::env::consts`: `DLL_PREFIX`, `DLL_SUFFIX` and `DLL_EXTENSION`

## `DLL_PREFIX`

```rust
pub const DLL_PREFIX: &str = os::DLL_PREFIX;
```

`std::env::consts::DLL_PREFIX`. Stable since 1.0.0.

Specifies the filename prefix, if any, used for shared libraries on this platform.
This is either `"lib"` or an empty string. (`""`).

## `DLL_SUFFIX`

```rust
pub const DLL_SUFFIX: &str = os::DLL_SUFFIX;
```

`std::env::consts::DLL_SUFFIX`. Stable since 1.0.0.

Specifies the filename suffix, if any, used for shared libraries on this platform.
An example value may be: `".so"`, `".elf"`, or `".dll"`.

The possible values are identical to those of [`DLL_EXTENSION`](#dll_extension), but with the leading period included.

## `DLL_EXTENSION`

```rust
pub const DLL_EXTENSION: &str = os::DLL_EXTENSION;
```

`std::env::consts::DLL_EXTENSION`. Stable since 1.0.0.

Specifies the file extension, if any, used for shared libraries on this platform that goes after the dot.
An example value may be: `"so"`, `"elf"`, or `"dll"`.

Full list of possible values

* `"so"`
* `"dylib"`
* `"dll"`
* `"sgxs"`
* `"a"`
* `"elf"`
* `"wasm"`
* `""` (an empty string)

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs#L1121).
