# `clippy::inline_asm_x86_intel_syntax` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.49.0.

Message: prefer AT&T x86 assembly syntax

## What it does

Checks for usage of Intel x86 assembly syntax.

## Why restrict this?

To enforce consistent use of AT&T x86 assembly syntax.

## Example

```rust,no_run
# #![feature(asm)]
# #[cfg(any(target_arch = "x86", target_arch = "x86_64"))]
# unsafe { let ptr = "".as_ptr();
# use std::arch::asm;
asm!("lea {}, [{}]", lateout(reg) _, in(reg) ptr);
# }
```

Use instead:

```rust,no_run
# #![feature(asm)]
# #[cfg(any(target_arch = "x86", target_arch = "x86_64"))]
# unsafe { let ptr = "".as_ptr();
# use std::arch::asm;
asm!("lea ({}), {}", in(reg) ptr, lateout(reg) _, options(att_syntax));
# }
```

Source: [`asm_syntax.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/asm_syntax.rs#L91).
