# `-C panic`, `-C force-unwind-tables` and `-C force-frame-pointers`: panics and stack walking

## panic

This option lets you control what happens when the code panics.

* `abort`: terminate the process upon panic
* `immediate-abort`: terminate the process upon panic, and do not call any panic hooks
* `unwind`: unwind the stack upon panic

If not specified, the default depends on the target.

If any crate in the crate graph uses `abort`, the final binary (`bin`, `dylib`, `cdylib`, `staticlib`) must also use `abort`.
If any crate in the crate graph uses `immediate-abort`, every crate in the graph must use `immediate-abort`.
If `std` is used as a `dylib` with `unwind`, the final binary must also use `unwind`.

## force-unwind-tables

This flag forces the generation of unwind tables. It takes one of the following
values:

* `y`, `yes`, `on`, `true` or no value: Unwind tables are forced to be generated.
* `n`, `no`, `off` or `false`: Unwind tables are not forced to be generated. If unwind
  tables are required by the target an error will be emitted.

The default if not specified depends on the target.

## force-frame-pointers

This flag forces the use of frame pointers. It takes one of the following
values:

* `y`, `yes`, `on`, `true` or no value: force-enable frame pointers.
* `n`, `no`, `off` or `false`: do not force-enable frame pointers. This does
  not necessarily mean frame pointers will be removed.

The default behaviour, if frame pointers are not force-enabled, depends on the
target.

Source: [`codegen-options`](https://doc.rust-lang.org/1.100.1/rustc/codegen-options/index.html#panic).
