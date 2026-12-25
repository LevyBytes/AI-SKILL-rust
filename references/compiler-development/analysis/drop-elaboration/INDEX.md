# Drop elaboration

- Open when newly built MIR contains `Drop` terminators for values that may already have been moved. [Dynamic drops and drop elaboration with drop flags](dynamic-drops-and-drop-flags.md).
- Open when working out which fields or locals still need dropping after a partial move. [Drop obligations](drop-obligations.md).
- Open when changing the pass that turns imprecise drops into static, conditional or open ones. [Drop elaboration in `rustc`: `Open` drops and cleanup paths](drop-elaboration-in-rustc.md).
- Open when a non-const `Drop` impl is reported in a const fn although the value was moved out. [Drop elaboration and const-eval](drop-elaboration-and-const-eval.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
