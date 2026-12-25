# `explicit_builtin_cfgs_in_flags` lint (deny by default)

The `explicit_builtin_cfgs_in_flags` lint detects builtin cfgs set via the `--cfg` flag.

## Example

```text
rustc --cfg unix
```

```rust,ignore (needs command line option)
fn main() {}
```

This will produce:

```text
error: unexpected `--cfg unix` flag
  |
  = note: config `unix` is only supposed to be controlled by `--target`
  = note: manually setting a built-in cfg can and does create incoherent behaviors
  = note: `#[deny(explicit_builtin_cfgs_in_flags)]` on by default
```

## Explanation

Setting builtin cfgs can and does produce incoherent behavior, it's better to the use
the appropriate `rustc` flag that controls the config. For example setting the `windows`
cfg but on Linux based target.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#explicit-builtin-cfgs-in-flags).
