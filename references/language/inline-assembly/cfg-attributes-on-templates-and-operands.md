# Inline assembly: attributes on template strings and operands

r[asm.attributes]

r[asm.attributes.supported-attributes]
Only the [`cfg`](../conditional-compilation/the-cfg-attribute.md) and [`cfg_attr`](../conditional-compilation/the-cfg-attr-attribute.md#the-cfg_attr-attribute) attributes are accepted semantically on inline assembly template strings and operands. Other attributes are parsed but rejected when the assembly macro is expanded.

```rust
# fn main() {}
# #[cfg(target_arch = "x86_64")]
core::arch::global_asm!(
    #[cfg(not(panic = "abort"))]
    ".cfi_startproc",
    // ...
    "ret",
    #[cfg(not(panic = "abort"))]
    ".cfi_endproc",
);
```

> [!NOTE]
> In `rustc`, the assembly macros implement handling of these attributes separately from the normal system that handles similar attributes in the language. This accounts for the limited kinds of attributes supported and may give rise to subtle differences in behavior.

r[asm.attributes.starts-with-template]
Syntactically there must be at least one template string before the first operand.

```rust,compile_fail
// This is rejected because `a = out(reg) x` does not parse as a
// template string.
core::arch::asm!(
    #[cfg(false)]
    a = out(reg) x, // ERROR.
    "",
);
```

Source: [`inline-assembly`](https://doc.rust-lang.org/1.100.1/reference/inline-assembly.html#attributes).
