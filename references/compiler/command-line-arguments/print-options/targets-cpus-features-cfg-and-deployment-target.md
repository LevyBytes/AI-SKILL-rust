# `--print cfg`, `target-list`, `target-cpus`, `target-features` and `deployment-target`: what a target offers

## `cfg`

List of cfg values. See [conditional compilation](../../../language/conditional-compilation/configuration-predicates.md) for more information about cfg values.

Example (for `x86_64-unknown-linux-gnu`):

```bash
$ rustc --print cfg a.rs
debug_assertions
panic="unwind"
target_abi=""
target_arch="x86_64"
target_endian="little"
target_env="gnu"
target_family="unix"
target_feature="fxsr"
target_feature="sse"
target_feature="sse2"
target_has_atomic="16"
target_has_atomic="32"
target_has_atomic="64"
target_has_atomic="8"
target_has_atomic="ptr"
target_os="linux"
target_pointer_width="64"
target_vendor="unknown"
unix
```

## `target-list`

List of known targets. The target may be selected with the `--target` flag.

## `target-cpus`

List of available CPU values for the current target. The target CPU may be selected with
the [`-C target-cpu=val` flag](../codegen-options/target-cpu-tune-cpu-and-target-feature.md#target-cpu).

## `target-features`

List of available target features for the *current target*.

Target features may be enabled with the **unsafe**
[`-C target-feature=val` flag](../codegen-options/target-cpu-tune-cpu-and-target-feature.md#target-feature).

See [known issues](../../targets/target-feature-problems.md) for more details.

## `deployment-target`

The currently selected [deployment target](https://developer.apple.com/library/archive/documentation/DeveloperTools/Conceptual/cross_development/Configuring/configuring.html) (or minimum OS version) for the selected Apple
platform target.

This value can be used or passed along to other components alongside a Rust build that need
this information, such as C compilers. This returns rustc's minimum supported deployment target
if no `*_DEPLOYMENT_TARGET` variable is present in the environment, or otherwise returns the
variable's parsed value.

Source: [`print-options`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments/print-options.html#cfg).
