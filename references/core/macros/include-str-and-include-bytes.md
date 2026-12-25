# `include_str!` and `include_bytes!` macros

## `include_str!`

```rust
macro_rules! include_str {
    ($file:expr $(,)?) => { ... };
}
```

`std::include_str`, also `core::include_str`. Stable since 1.0.0.

Includes a UTF-8 encoded file as a string.

The file is located relative to the current file (similarly to how
modules are found). The provided path is interpreted in a platform-specific
way at compile time. So, for instance, an invocation with a Windows path
containing backslashes `\` would not compile correctly on Unix.

This macro will yield an expression of type `&'static str` which is the
contents of the file.

### Examples

Assume there are two files in the same directory with the following
contents:

File 'spanish.in':

```text
adiós
```

File 'main.rs':

```rust,ignore
fn main() {
    let my_str = include_str!("spanish.in");
    assert_eq!(my_str, "adiós\n");
    print!("{my_str}");
}
```

Compiling 'main.rs' and running the resulting binary will print "adiós".

## `include_bytes!`

```rust
macro_rules! include_bytes {
    ($file:expr $(,)?) => { ... };
}
```

`std::include_bytes`, also `core::include_bytes`. Stable since 1.0.0.

Includes a file as a reference to a byte array.

The file is located relative to the current file (similarly to how
modules are found). The provided path is interpreted in a platform-specific
way at compile time. So, for instance, an invocation with a Windows path
containing backslashes `\` would not compile correctly on Unix.

This macro will yield an expression of type `&'static [u8; N]` which is
the contents of the file.

### Examples

Assume there are two files in the same directory with the following
contents:

File 'spanish.in':

```text
adiós
```

File 'main.rs':

```rust,ignore
fn main() {
    let bytes = include_bytes!("spanish.in");
    assert_eq!(bytes, b"adi\xc3\xb3s\n");
    print!("{}", String::from_utf8_lossy(bytes));
}
```

Compiling 'main.rs' and running the resulting binary will print "adiós".

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1327).
