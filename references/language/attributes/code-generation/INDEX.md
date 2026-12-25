# Code generation attributes

- Open when suggesting, forcing or forbidding that a function body is copied into its callers. [Code generation attributes: the `inline` attribute](the-inline-attribute.md).
- Open when a function is unlikely to be called and the compiler should know that to produce better code. [The `cold` attribute](the-cold-attribute.md).
- Open when a function body must be written completely in `naked_asm!` without compiler prologue and epilogue. [The `naked` attribute](the-naked-attribute.md).
- Open when the compiler must not optimize code patterns on the assumption that certain library functions exist. [The `no_builtins` attribute](the-no-builtins-attribute.md).
- Open when a function is compiled for CPU instructions beyond the baseline and the rules or the exact feature names are needed. [`target_feature` and the feature names of each architecture](target-features/INDEX.md).
- Open when adding caller tracking to functions, trait methods or `extern` declarations, or when a function pointer loses the location. [The `track_caller` attribute: where it applies and its limitations](the-track-caller-attribute.md).
- Open when a panic message or `Location` shows an unexpected line and nested tracked calls must be followed. [The `track_caller` attribute: behavior of `Location::caller`](track-caller-behavior.md).
- Open when one ARMv4T or ARMv5TE program mixes `arm::a32` and `arm::t32` functions. [The `instruction_set` attribute: ARM and Thumb code](the-instruction-set-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
