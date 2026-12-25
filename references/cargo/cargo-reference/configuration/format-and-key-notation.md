# Configuration format and how configuration keys are written

## Configuration format

Configuration files are written in the [TOML format](https://toml.io/) (like the
manifest), with simple key-value pairs inside of sections (tables). The
following is a quick overview of all settings, with detailed descriptions
found below.

The full example is in [format-and-key-notation-example.toml](../../../../assets/cargo/format-and-key-notation-example.toml), 158 lines.

## Configuration keys

This section documents all configuration keys. The description for keys with
variable parts are annotated with angled brackets like `target.<tuple>` where
the `<tuple>` part can be any [target tuple](../../appendix-glossary/target-and-test-targets.md#target) like
`target.x86_64-pc-windows-msvc`.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#configuration-format).
