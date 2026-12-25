# `-W`, `--force-warn`, `-A`, `-D`, `-F` and `--cap-lints`: setting lint levels

## `-W`: set lint warnings

This flag will set which lints should be set to the [warn level](../lints/allow-warn-and-deny.md#warn).

_Note:_ The order of these lint level arguments is taken into account, see [lint level via compiler flag](../lints/via-compiler-flag.md) for more information.

## `--force-warn`: force a lint to warn

This flag sets the given lint to the [forced warn level](../lints/force-warn-and-forbid.md#force-warn) and the level cannot be overridden, even ignoring the [lint caps](../lints/capping-lints.md).

## `-A`: set lint allowed

This flag will set which lints should be set to the [allow level](../lints/allow-warn-and-deny.md#allow).

_Note:_ The order of these lint level arguments is taken into account, see [lint level via compiler flag](../lints/via-compiler-flag.md) for more information.

## `-D`: set lint denied

This flag will set which lints should be set to the [deny level](../lints/allow-warn-and-deny.md#deny).

_Note:_ The order of these lint level arguments is taken into account, see [lint level via compiler flag](../lints/via-compiler-flag.md) for more information.

## `-F`: set lint forbidden

This flag will set which lints should be set to the [forbid level](../lints/force-warn-and-forbid.md#forbid).

_Note:_ The order of these lint level arguments is taken into account, see [lint level via compiler flag](../lints/via-compiler-flag.md) for more information.

## `--cap-lints`: set the most restrictive lint level

This flag lets you 'cap' lints, for more, [see here](../lints/capping-lints.md).

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html#-w-set-lint-warnings).
