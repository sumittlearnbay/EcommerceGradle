// AST module
use std::collections::HashMap;
use aura_shared::Value;

#[derive(Debug, Clone, PartialEq)]
pub enum Token {
    Module, Fn, Let, Entity, Struct, Trait, Impl, Enum, Match, If, Else, Return,
    Ident(String), IntLit(i64), StrLit(String), BoolLit(bool),
    LeftParen, RightParen, LeftBrace, RightBrace, LeftBracket, RightBracket,
    Colon, Semicolon, Comma, Dot, Arrow, Assign, LessThanOrEqual, EqualEqual, DoubleColon,
    Plus, Minus, Star,
}

#[derive(Debug, Clone)]
pub enum Expr {
    Literal(Value),
    Variable(String),
    Binary(Box<Expr>, Token, Box<Expr>),
    Call(String, Vec<Expr>),
    GetField(Box<Expr>, String),
    Instantiate(String, HashMap<String, Expr>),
}

#[derive(Debug, Clone)]
pub enum Stmt {
    Let(String, Expr),
    Expr(Expr),
    Return(Option<Expr>),
    If(Expr, Vec<Stmt>, Vec<Stmt>),
}
