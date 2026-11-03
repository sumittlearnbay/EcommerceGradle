# Feature Traceability Matrix

This document tracks the implementation status of each AuraLang feature across the entire toolchain.

---

## Language Core

**Feature**: Variables
- **Lexer**: `Token::Let`, `Token::Ident` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: `Parser::parse_stmt` -> `Stmt::Let` | `aura-cli/src/compiler_main.rs:304`
- **AST**: `Stmt::Let`, `Expr::Variable` | `aura-cli/src/compiler_main.rs:141, 145`
- **CodeGen**: `compile_stmt` -> `Opcode::StoreVar`, `compile_expr` -> `Opcode::LoadVar` | `aura-cli/src/compiler_main.rs:360, 370`
- **Opcode**: `StoreVar(String)`, `LoadVar(String)` | `aura-shared/src/lib.rs:7-8`
- **VM**: `Opcode::StoreVar`, `Opcode::LoadVar` handlers | `aura-avm/src/lib.rs:113, 122`
- **Runtime**: `StackFrame.variables` HashMap | `aura-avm/src/lib.rs:6`
- **Status**: COMPLETE

**Feature**: Constants (Literals)
- **Lexer**: `Token::IntLit`, `Token::StrLit`, `Token::BoolLit` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: `Parser::parse_primary` -> `Expr::Literal` | `aura-cli/src/compiler_main.rs:224-226`
- **AST**: `Expr::Literal(Value)` | `aura-cli/src/compiler_main.rs:139`
- **CodeGen**: `compile_expr` -> `Opcode::LoadConst` | `aura-cli/src/compiler_main.rs:366`
- **Opcode**: `LoadConst(Value)` | `aura-shared/src/lib.rs:6`
- **VM**: `Opcode::LoadConst` handler | `aura-avm/src/lib.rs:109`
- **Runtime**: Pushes value to `evaluation_stack` | `aura-avm/src/lib.rs:110`
- **Status**: COMPLETE

**Feature**: Arithmetic
- **Lexer**: `Token::Plus`, `Token::Minus`, `Token::Star` | `aura-cli/src/compiler_main.rs:72, 76, 80`
- **Parser**: `Parser::parse_additive`, `Parser::parse_multiplicative` | `aura-cli/src/compiler_main.rs:180, 189`
- **AST**: `Expr::Binary` | `aura-cli/src/compiler_main.rs:140`
- **CodeGen**: `compile_expr` -> `Opcode::Add`, `Sub`, `Mul` | `aura-cli/src/compiler_main.rs:386-388`
- **Opcode**: `Add`, `Sub`, `Mul` | `aura-shared/src/lib.rs:14-16`
- **VM**: Handlers for `Add`, `Sub`, `Mul` | `aura-avm/src/lib.rs:164, 173, 182`
- **Runtime**: VM handlers only implement integer arithmetic.
- **Status**: PARTIAL

**Feature**: Functions / Parameters / Return values
- **Lexer**: `Token::Fn`, `Token::Return` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: Top-level loop for `Fn`, `Parser::parse_stmt` for `Return` | `aura-cli/src/compiler_main.rs:444, 313`
- **AST**: `FunctionBlock`, `Stmt::Return` | `aura-shared/src/lib.rs:48`, `aura-cli/src/compiler_main.rs:146`
- **CodeGen**: `compile_stmt` -> `Opcode::Return` | `aura-cli/src/compiler_main.rs:377`
- **Opcode**: `Call(String, usize)`, `Return` | `aura-shared/src/lib.rs:11, 12`
- **VM**: `execute_function`, `Opcode::Call`, `Opcode::Return` handlers | `aura-avm/src/lib.rs:88, 281, 353`
- **Runtime**: `StackFrame` creation and management.
- **Status**: COMPLETE

**Feature**: Recursion
- **Lexer**: N/A
- **Parser**: N/A
- **AST**: N/A
- **CodeGen**: N/A
- **Opcode**: `Call`
- **VM**: `execute_function` can call itself with a new stack frame.
- **Runtime**: Works due to the function call implementation.
- **Status**: COMPLETE

**Feature**: Structs / Entities
- **Lexer**: `Token::Struct`, `Token::Entity` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: Top-level loop for definition, `Parser::parse_primary` for instantiation | `aura-cli/src/compiler_main.rs:430, 245`
- **AST**: `program.entities`, `Expr::Instantiate` | `aura-shared/src/lib.rs:54`, `aura-cli/src/compiler_main.rs:143`
- **CodeGen**: `compile_expr` -> `Opcode::Instantiate` | `aura-cli/src/compiler_main.rs:375`
- **Opcode**: `Instantiate(String)` | `aura-shared/src/lib.rs:13`
- **VM**: `Opcode::Instantiate` handler | `aura-avm/src/lib.rs:150`
- **Runtime**: `Value::Object` creation.
- **Status**: COMPLETE

**Feature**: Traits
- **Lexer**: `Token::Trait`, `Token::Impl` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: MISSING
- **AST**: MISSING
- **CodeGen**: MISSING
- **Opcode**: `Trait`, `Impl` opcodes exist | `aura-shared/src/lib.rs:27-28`
- **VM**: Placeholder handlers exist | `aura-avm/src/lib.rs:268, 272`
- **Runtime**: MISSING
- **Status**: MISSING

**Feature**: Generics
- **Lexer**: MISSING (Handles `<` and `>` but not as generic markers)
- **Parser**: MISSING
- **AST**: MISSING
- **CodeGen**: MISSING
- **Opcode**: `Generic`, `GenericInstance` opcodes exist | `aura-shared/src/lib.rs:29-30`
- **VM**: Placeholder handlers exist | `aura-avm/src/lib.rs:276, 280`
- **Runtime**: MISSING
- **Status**: MISSING

**Feature**: Enums
- **Lexer**: `Token::Enum`, `Token::DoubleColon` | `aura-cli/src/compiler_main.rs:55, 79`
- **Parser**: MISSING. `DoubleColon` is handled as a hack to create a string literal. | `aura-cli/src/compiler_main.rs:277`
- **AST**: MISSING
- **CodeGen**: MISSING
- **Opcode**: `Value::Enum` exists, but no opcode to create it. | `aura-shared/src/lib.rs:44`
- **VM**: `println` handler can print an Enum value, but there is no way to create one. | `aura-avm/src/lib.rs:291`
- **Runtime**: MISSING
- **Status**: MISSING

**Feature**: Match expressions
- **Lexer**: `Token::Match` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: MISSING
- **AST**: MISSING
- **CodeGen**: MISSING
- **Opcode**: `Match` opcode exists. | `aura-shared/src/lib.rs:25`
- **VM**: Handler for `Match` exists. | `aura-avm/src/lib.rs:241`
- **Runtime**: MISSING
- **Status**: MISSING

**Feature**: If/Else
- **Lexer**: `Token::If`, `Token::Else` | `aura-cli/src/compiler_main.rs:55`
- **Parser**: `Parser::parse_stmt` -> `Stmt::If` | `aura-cli/src/compiler_main.rs:320`
- **AST**: `Stmt::If` | `aura-cli/src/compiler_main.rs:147`
- **CodeGen**: `compile_stmt` generates `JumpIfFalse` and `Jump` opcodes. | `aura-cli/src/compiler_main.rs:382`
- **Opcode**: `JumpIfFalse(usize)`, `Jump(usize)` | `aura-shared/src/lib.rs:19-20`
- **VM**: Handlers for `JumpIfFalse` and `Jump`. | `aura-avm/src/lib.rs:200, 204`
- **Runtime**: VM instruction pointer manipulation.
- **Status**: COMPLETE

**Feature**: For loops / While loops / Break / Continue
- **Lexer**: MISSING
- **Parser**: MISSING
- **AST**: MISSING
- **CodeGen**: MISSING
- **Opcode**: `ForLoop`, `ForLoopEnd` exist but are unused. Others are missing. | `aura-shared/src/lib.rs:26`
- **VM**: Placeholder `ForLoop` handler exists. | `aura-avm/src/lib.rs:256`
- **Runtime**: MISSING
- **Status**: MISSING

---

## Collections

**Feature**: List / Map / Set
- **Lexer**: Handled as `Token::Ident`.
- **Parser**: Hardcoded logic in `parse_primary` to create collection literals. | `aura-cli/src/compiler_main.rs:236-238`
- **AST**: `Expr::Literal` with `Value::List`, `Value::Map`, `Value::Set`.
- **CodeGen**: `Opcode::LoadConst`.
- **Opcode**: `LoadConst(Value)`.
- **VM**: `Opcode::LoadConst` handler.
- **Runtime**: `Value` enum has `List`, `Map`, `Set` variants. | `aura-shared/src/lib.rs:41-43`
- **Status**: PARTIAL

**Feature**: List.add / List.size / Map.put
- **Lexer**: Handled as `Token::Ident`.
- **Parser**: Hardcoded logic in `parse_primary` to transform method calls into `Expr::Call` with special names. | `aura-cli/src/compiler_main.rs:268-271`
- **AST**: `Expr::Call`.
- **CodeGen**: Hardcoded logic in `compile_expr` to generate `ListAdd` and `MapPut` opcodes. | `aura-cli/src/compiler_main.rs:393, 397`
- **Opcode**: `ListAdd`, `MapPut`. | `aura-shared/src/lib.rs:21-22`
- **VM**: Handlers for `ListAdd`, `MapPut`. `size` is a hardcoded `Opcode::Call` handler. | `aura-avm/src/lib.rs:208, 219, 300`
- **Runtime**: VM handlers mutate collection values.
- **Status**: PARTIAL

**Feature**: Map.get / Set.contains
- **Lexer**: MISSING
- **Parser**: MISSING
- **AST**: MISSING
- **CodeGen**: MISSING
- **Opcode**: MISSING
- **VM**: MISSING
- **Runtime**: MISSING
- **Status**: MISSING

---

## Runtime

**Feature**: Stack Frames / Function Calls
- **Status**: COMPLETE

**Feature**: Object Allocation / Field Access
- **Status**: COMPLETE

**Feature**: Global Variables
- **Status**: COMPLETE

**Feature**: Serialization / Bytecode Loading
- **Status**: COMPLETE

---

## Enterprise Features

**Feature**: ORM / SQLite
- **Lexer**: N/A
- **Parser**: N/A
- **AST**: N/A
- **CodeGen**: N/A
- **Opcode**: N/A
- **VM**: Prints a `CREATE TABLE` string to the console. `rusqlite` dependency is unused. | `aura-avm/src/lib.rs:70`
- **Runtime**: N/A
- **Status**: MOCKED

**Feature**: Telemetry (Prometheus, OpenTelemetry)
- **Lexer**: N/A
- **Parser**: N/A
- **AST**: N/A
- **CodeGen**: N/A
- **Opcode**: N/A
- **VM**: Prints a string about OpenTelemetry to the console. | `aura-avm/src/lib.rs:78`
- **Runtime**: N/A
- **Status**: MOCKED

**Feature**: Fibers / Async / Actors / Kafka / REST / HTTP Client / Security / FFI
- **Status**: MISSING
