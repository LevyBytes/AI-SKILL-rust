# `std::ops::ControlFlow` enum, with its methods

- Open when working with `ControlFlow`: used to tell an operation whether it should exit early or go on as usual. [`std::ops::ControlFlow` enum](control-flow-enum.md).
- Open when only the variant matters and not the value inside. [`ControlFlow`: `is_break` and `is_continue`](is-break-and-is-continue.md).
- Open when the payload of one variant is wanted as an `Option` or a `Result`. [`ControlFlow`: `break_value`, `continue_value`, `break_ok` and `continue_ok`](converting-to-option-and-result.md).
- Open when the value inside one variant must be converted while the other stays. [`ControlFlow`: `map_break` and `map_continue`](map-break-and-map-continue.md).
- Open when both variants hold the same type and it does not matter which one it is. [`ControlFlow`: `into_value`](into-value.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
