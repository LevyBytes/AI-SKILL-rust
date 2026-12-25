# `core::arch` assembly macros: `asm!`, `naked_asm!` and `global_asm!`

## `asm!`

```rust
pub macro asm("assembly template", $(operands,)* $(options($(option),*))?) {
    ...
}
```

`core::arch::asm`. Stable since 1.59.0.

Inline assembly.

Refer to [Rust By Example](../../by-example/unsafe-operations/inline-assembly-basic-usage.md) for a usage guide and the [reference](../../language/inline-assembly/supported-architectures-and-example.md) for
detailed information about the syntax and available options.

## `naked_asm!`

```rust
pub macro naked_asm("assembly template", $(operands,)* $(options($(option),*))?) {
    ...
}
```

`core::arch::naked_asm`. Stable since 1.88.0.

Inline assembly used in combination with `#[naked]` functions.

Refer to [Rust By Example](../../by-example/unsafe-operations/inline-assembly-basic-usage.md) for a usage guide and the [reference](../../language/inline-assembly/supported-architectures-and-example.md) for
detailed information about the syntax and available options.

## `global_asm!`

```rust
pub macro global_asm("assembly template", $(operands,)* $(options($(option),*))?) {
    ...
}
```

`core::arch::global_asm`. Stable since 1.59.0.

Module-level inline assembly.

Refer to [Rust By Example](../../by-example/unsafe-operations/inline-assembly-basic-usage.md) for a usage guide and the [reference](../../language/inline-assembly/supported-architectures-and-example.md) for
detailed information about the syntax and available options.

Source: [`arch.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/arch.rs#L24).
