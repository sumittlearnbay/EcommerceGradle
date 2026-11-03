# Top 20 Highest-Value Changes

This list prioritizes changes based on their impact on correctness, stability, and feature completeness versus their implementation complexity and risk.

---

| Rank | Change | Impact | Complexity | Risk |
|---|---|---|---|---|
| 1 | **Replace `panic!` with `Result` in Parser** | **Critical** | Medium | Low |
|   | *File*: `aura-cli/src/compiler_main.rs:160` | Prevents compiler crashes on any syntax error. Unlocks ability to report multiple errors. | Requires changing function signatures to return `Result`. | Low, but tedious. |
| 2 | **Replace `unwrap()` in VM** | **Critical** | Medium | Low |
|   | *File*: `aura-avm/src/lib.rs:164` | Prevents VM panics on valid (but unexpected) bytecode sequences. | Requires adding error handling for stack operations. | Low. |
| 3 | **Rewrite Parser using a Library (e.g., `nom` or `pest`)** | **High** | High | Medium |
|   | *File*: `aura-cli/src/compiler_main.rs` | The current parser is a dead end. A proper parser generator is required for any new features. | Requires learning a new library and rewriting the entire parsing logic. | High risk of introducing new bugs during the rewrite. |
| 4 | **Split `compiler_main.rs` into Modules** | **High** | Low | Low |
|   | *File*: `aura-cli/src/compiler_main.rs` | Improves maintainability. | Create `lexer.rs`, `parser.rs`, `ast.rs`, `codegen.rs`. | Low. |
| 5 | **Implement Full Enum Support** | **High** | Medium | Low |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | Unlocks a core language feature. | Requires new AST nodes, parser rules, and VM logic. | Low. |
| 6 | **Implement Full `match` Expression Support** | **High** | Medium | Medium |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | Unlocks a core language feature. | Requires significant parser and codegen work for branches. | Medium risk of off-by-one errors in jump offsets. |
| 7 | **Remove Hardcoded VM Function Calls** | **High** | Medium | Low |
|   | *File*: `aura-avm/src/lib.rs:285` | Decouples the VM from built-in functions, making it more extensible. | Create a table of built-in functions and look them up by name. | Low. |
| 8 | **Implement `while` Loops** | **Medium** | Low | Low |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | Adds a fundamental loop construct. | Simpler than `for` loops. Requires new opcodes and parser rules. | Low. |
| 9 | **Implement `Map.get` and `Set.contains`** | **Medium** | Low | Low |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | Completes the collection API. | Requires new opcodes and VM handlers. | Low. |
| 10 | **Remove Unused Dependencies (`tokio`, `rusqlite`)** | **Low** | Low | Low |
|   | *File*: `aura-avm/Cargo.toml` | Reduces bloat and clarifies the project's actual capabilities. | Remove lines from `Cargo.toml`. | Low. |
| 11 | **Add a Bytecode Verifier** | **Medium** | Medium | Low |
|   | *File*: `aura-avm/src/lib.rs` | Prevents crashes from malformed bytecode before execution begins. | Add a pass that checks jump targets and stack integrity. | Low. |
| 12 | **Implement `for` Loops** | **High** | High | Medium |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | A complex but essential feature. | Requires handling iterators, which the language doesn't have yet. | High complexity until iterators are designed. |
| 13 | **Add `break` and `continue`** | **Medium** | Medium | Medium |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | Essential loop control. | Requires the compiler to know the start/end jump addresses of the current loop. | Medium complexity. |
| 14 | **Improve VM Performance (Reduce Cloning)** | **Medium** | Medium | Medium |
|   | *File*: `aura-avm/src/lib.rs` | Improves runtime speed. | Requires using references and lifetimes more effectively. | Medium risk of introducing borrow checker errors. |
| 15 | **Implement Full Trait Support** | **High** | High | High |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | A cornerstone of a modern language. | Requires virtual dispatch tables (vtables) or a similar mechanism. | High complexity. |
| 16 | **Implement Full Generic Support** | **High** | High | High |
|   | *Files*: `aura-cli/src/compiler_main.rs`, `aura-avm/src/lib.rs` | Another cornerstone feature. | Requires monomorphization in the compiler or tagged values in the VM. | High complexity. |
| 17 | **Add a Basic Test Suite** | **High** | Medium | Low |
|   | *New Files* | Catches regressions and validates features. | Create a `tests` directory with integration tests that compile and run `.aura` files. | Low. |
| 18 | **VM Sandboxing** | **Critical** | High | High |
|   | *File*: `aura-avm/src/lib.rs` | Essential for security. | Prevent the VM from accessing the file system or network directly. | High complexity. |
| 19 | **Remove Mocked Enterprise Features** | **Low** | Low | Low |
|   | *File*: `aura-avm/src/lib.rs:70, 78` | Improves honesty and clarity of the project. | Delete the `println!` statements. | Low. |
| 20 | **Add `aura-compiler` to Workspace `Cargo.toml`** | **Low** | Low | Low |
|   | *File*: `Cargo.toml` | Ensures the compiler is included in workspace commands. | Add the path to the `members` array. | Low. |
