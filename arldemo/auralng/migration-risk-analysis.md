# Pest Migration Risk Analysis

This document identifies potential risks associated with the migration to a `pest`-based parser and defines a clear strategy for rollback in case of critical failure.

---

## 1. Risk Assessment

| Risk ID | Description | Probability | Impact | Mitigation Strategy |
|---|---|---|---|---|
| **RISK-01** | **Grammar Incompleteness** | **Medium** | **High** | The `pest` grammar might miss edge cases or subtle syntactic rules from the target language spec, leading to incorrect parses for valid code. | **Mitigation**: Implement a comprehensive validation suite that compares the AST output of both parsers for a large corpus of AuraLang code. The dual-parser strategy is the primary mitigation for this risk. |
| **RISK-02** | **AST Builder Bugs** | **High** | **High** | The new AST Builder, which translates the Pest CST to our AST, could contain bugs, leading to a semantically incorrect AST even if the parse is correct. | **Mitigation**: Same as RISK-01. The AST comparison suite will catch these discrepancies. Also, write focused unit tests for the AST builder module. |
| **RISK-03** | **Performance Regression** | **Low** | **Medium** | The generated `pest` parser could be significantly slower than the hand-written one, impacting compiler performance for large files. | **Mitigation**: `pest` is known to be very fast. Benchmark the dual parsers on a set of large, generated source files. If a significant regression is found, `pest` offers optimization techniques (e.g., using silent rules). |
| **RISK-04** | **Build Complexity** | **Low** | **Low** | Integrating the `pest` procedural macros and build-time parser generation could complicate the `cargo build` process. | **Mitigation**: Follow the standard `pest` integration patterns. This is a well-trodden path in the Rust ecosystem. |
| **RISK-05** | **Migration Effort Underestimation** | **Medium** | **Medium** | The effort required to write the AST builder for the full language grammar could be higher than estimated. | **Mitigation**: Implement the migration incrementally, starting with the subset of the language that the legacy parser already supports. This allows for continuous validation and progress tracking. |

---

## 2. Rollback Strategy

The dual-parser architecture is the key to a safe and reversible migration. If the Pest migration is deemed a failure at any point before the final cut-over, the following steps will be taken to roll back to the legacy parser.

**Rollback Trigger Conditions:**

- The AST validation suite shows persistent, unresolvable semantic differences between the two parsers (failure to mitigate RISK-01/02).
- A critical performance regression is identified that cannot be optimized (failure to mitigate RISK-03).
- The migration falls significantly behind schedule with no clear path to completion (failure to mitigate RISK-05).

**Rollback Steps:**

1.  **Default to Legacy Parser**: In the compiler's main function, change the default parser from `pest` back to `legacy`. The `--parser` flag is removed.
    ```rust
    // In compiler_main.rs
    // let ast = run_parser(source, "pest"); // This line is changed...
    let ast = run_legacy_parser(source); // ...back to this.
    ```
2.  **Remove Pest Dependencies**: In `aura-cli/Cargo.toml`, remove the `pest` and `pest_derive` dependencies.
3.  **Delete Pest-Related Files**: The following files and directories, which were created in parallel, are deleted:
    - `aura-cli/src/auralang.pest`
    - `aura-cli/src/pest_parser.rs` (or equivalent module)
    - `aura-cli/src/ast_builder.rs` (or equivalent module)
    - The `build.rs` file if it was used for parser generation.
4.  **Remove Dual-Parser Test Harness**: The test suite logic for comparing the two parsers is removed, and tests revert to only validating the legacy parser's output.

**Conclusion on Rollback**:

The risk of needing to roll back is **low**. The parallel, non-destructive nature of the migration means that the legacy parser remains fully functional throughout the process. A rollback can be executed quickly and safely, with zero impact on the existing, working compiler pipeline.
