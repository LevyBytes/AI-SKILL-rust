# `panic` profile setting: unwind or abort

The `panic` setting controls the [`-C panic` flag](../../../compiler/command-line-arguments/codegen-options/panic-unwind-tables-and-frame-pointers.md#panic) which controls which panic
strategy to use.

The valid options are:

* `"unwind"`: Unwind the stack upon panic.
* `"abort"`: Terminate the process upon panic.

When set to `"unwind"`, the actual value depends on the default of the target
platform. For example, the NVPTX platform does not support unwinding, so it
always uses `"abort"`.

Tests, benchmarks, build scripts, and proc macros ignore the `panic` setting.
The `rustc` test harness currently requires `unwind` behavior. See the
[`panic-abort-tests`](../unstable-features/compiler-and-profile-settings/panic-abort-tests.md) unstable flag which enables `abort` behavior.

Additionally, when using the `abort` strategy and building a test, all of the
dependencies will also be forced to build with the `unwind` strategy.

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#panic).
