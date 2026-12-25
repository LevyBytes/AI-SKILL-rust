# Pretty printing and misc directives: `revisions`, `forbid-output` and `reference`

See [Pretty-printer](../pretty-printer-tests.md).

## Misc directives

- `no-auto-check-cfg` - disable auto check-cfg (only for `--check-cfg` tests)
- [`revisions`](../revisions.md) - compile multiple times
- [`forbid-output`](../incremental-tests.md) - check that output does not contain a specified string
- [`reference`](https://github.com/rust-lang/reference/blob/master/docs/authoring.md#test-rule-annotations) - an annotation linking to a rule in the reference
- `disable-gdb-pretty-printers` - disable gdb pretty printers for debuginfo tests

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md#pretty-printing).
