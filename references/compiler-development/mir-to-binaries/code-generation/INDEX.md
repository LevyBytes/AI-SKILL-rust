# Code generation and LLVM

- Open when asking what LLVM IR and modules are and how rustc hands work to its backend. [Code generation: LLVM, linking and metadata](what-is-llvm-and-how-rustc-uses-it.md).
- Open when an LLVM bugfix must be backported or rustc moved to a new LLVM release. [Updating Rust's LLVM fork](updating-llvm/INDEX.md).
- Open when LLVM crashes, miscompiles or optimizes badly and the cause must be isolated and reported. [Debugging LLVM and codegen bugs](debugging-llvm/INDEX.md).
- Open when codegen code is shared between LLVM, Cranelift and GCC through traits. [Backend agnostic codegen](backend-agnostic-codegen/INDEX.md).
- Open when panic locations must point at the caller, in const evaluation or generated code. [Implicit caller location: `#[track_caller]`](implicit-caller-location/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
