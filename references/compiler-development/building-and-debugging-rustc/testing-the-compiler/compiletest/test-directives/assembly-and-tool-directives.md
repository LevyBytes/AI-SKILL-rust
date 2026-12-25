# Assembly and tool-specific directives: `assembly-output`, `skip-filecheck` and flags

## Assembly

| Directive         | Explanation                   | Supported test suites | Possible values                        |
|-------------------|-------------------------------|-----------------------|----------------------------------------|
| `assembly-output` | Assembly output kind to check | `assembly`            | `emit-asm`, `bpf-linker`, `ptx-linker` |

## Tool-specific directives

The following directives affect how certain command-line tools are invoked, in
test suites that use those tools:

- `skip-filecheck` avoids running LLVM's `FileCheck` tool in tests that would normally run it to check output.
  - Used by codegen tests, assembly tests, and mir-opt tests.
- `filecheck-flags` adds extra flags when running LLVM's `FileCheck` tool.
  - Used by [codegen tests](../codegen-tests.md),
  [assembly tests](../assembly-tests.md), and
  [MIR-opt tests](../mir-opt-tests.md).
- `llvm-cov-flags` adds extra flags when running LLVM's `llvm-cov` tool.
  - Used by [coverage tests](../coverage-tests.md) in `coverage-run` mode.

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md#assembly).
