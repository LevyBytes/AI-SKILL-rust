# `--print relocation-models`, `code-models` and `tls-models`: valid model names

## `relocation-models`

List of relocation models. Relocation models may be selected with the
[`-C relocation-model=val` flag](../codegen-options/relocation-model-code-model-and-relro-level.md#relocation-model).

Example:

```bash
$ rustc --print relocation-models a.rs
Available relocation models:
    static
    pic
    pie
    dynamic-no-pic
    ropi
    rwpi
    ropi-rwpi
    default
```

## `code-models`

List of code models. Code models may be selected with the
[`-C code-model=val` flag](../codegen-options/relocation-model-code-model-and-relro-level.md#code-model).

Example:

```bash
$ rustc --print code-models a.rs
Available code models:
    tiny
    small
    kernel
    medium
    large
```

## `tls-models`

List of Thread Local Storage models supported. The model may be selected with the
`-Z tls-model=val` flag.

Example:

```bash
$ rustc --print tls-models a.rs
Available TLS models:
    global-dynamic
    local-dynamic
    initial-exec
    local-exec
    emulated
```

Source: [`print-options`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments/print-options.html#relocation-models).
