# Constant evaluation and the interpreter

- Open when an array length, enum discriminant or pattern needs a value at compile time. [Constant evaluation: `const_eval_*` queries and `valtree`s](constant-evaluation.md).
- Open when asking what the interpreter shares with Miri and when an array length such as `FOO - 42` gets evaluated. [The const interpreter: from a constant's use site to its MIR](from-use-site-to-mir.md).
- Open when `Operand::Immediate` values change with each MIR statement, or `op_to_const` converts the result. [The const interpreter: memory and operands during evaluation, and the final `ConstValue`](operands-and-the-final-const-value.md).
- Open when converting a `ConstValue`, `Scalar` or allocation, or finding where a stack frame for a constant is made. [Interpreter datastructures and entry points](datastructures-and-entry-points.md).
- Open when a pointer in const evaluation or Miri refers to an `AllocId`, global memory or an exotic allocation. [Interpreter memory: allocations, provenance and pointer values](interpreter-memory.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
