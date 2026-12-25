# `module_path!` macro

```rust
macro_rules! module_path {
    () => { ... };
}
```

`std::module_path`, also `core::module_path`. Stable since 1.0.0.

Expands to a string that represents the current module path.

The current module path can be thought of as the hierarchy of modules
leading back up to the crate root. The first component of the path
returned is the name of the crate currently being compiled.

## Examples

```rust
mod test {
    pub fn foo() {
        assert!(module_path!().ends_with("test"));
    }
}

test::foo();
```

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1391).
