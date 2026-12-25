# Backend agnostic codegen

- Open when asking what moved to `rustc_codegen_ssa` in 2018 and which parts stayed LLVM specific. [Refactoring `rustc_codegen_llvm`: the code before and after](refactoring-before-and-after.md).
- Open when `Value`, `BasicBlock` or `Type` is a type parameter in shared codegen code. [Backend agnostic codegen: `CodegenCx`, `Builder` and generic values](generic-types-and-structures.md).
- Open when writing a new backend, or a function generic over `BuilderMethods` must be understood. [Backend agnostic codegen: traits a backend implements](traits-and-interface.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
