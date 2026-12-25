# `named_asm_labels` lint (deny by default)

The `named_asm_labels` lint detects the use of named labels in the
inline `asm!` macro.

## Example

```rust,compile_fail
# #![feature(asm_experimental_arch)]
use std::arch::asm;

fn main() {
    unsafe {
        asm!("foo: bar");
    }
}
```

This will produce:

```text
error: avoid using named labels in inline assembly
 --> lint_example.rs:6:15
  |
6 |         asm!("foo: bar");
  |               ^^^
  |
  = help: only local labels of the form `<number>:` should be used in inline asm
  = note: see the asm section of Rust By Example <https://doc.rust-lang.org/nightly/rust-by-example/unsafe/asm.html#labels> for more information
  = note: `#[deny(named_asm_labels)]` on by default
```

## Explanation

LLVM is allowed to duplicate inline assembly blocks for any
reason, for example when it is in a function that gets inlined. Because
of this, GNU assembler [local labels](https://sourceware.org/binutils/docs/as/Symbol-Names.html#Local-Labels) *must* be used instead of labels
with a name. Using named labels might cause assembler or linker errors.

See the explanation in [Rust By Example](../../../by-example/unsafe-operations/labels.md) for more details.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#named-asm-labels).
