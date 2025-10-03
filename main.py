#!/usr/bin/env python3

from enum import Enum
import ast

at = None
with open("test.py") as f:
	src = f.readlines()
	at = ast.parse("\n".join(src))

if at == None:
	exit(1)

code = []

class Operation(Enum):
	JnS = 0
	Load = 1
	Store = 2
	Add = 3 
	Subt = 4
	Input = 5
	Output = 6
	Halt = 7
	Skipcond = 8
	Jump = 9
	Clear = 10
	AddI = 11
	JumpI = 12
	LoadI = 13
	StoreI = 14
	LoadA = 15

	def __repr__(self):
		match self:
			case Operation.JnS:
				return "JnS"
			case Operation.Load:
				return "Load"
			case Operation.Store:
				return "Store"
			case Operation.Add:
				return "Add" 
			case Operation.Subt:
				return "Subt"
			case Operation.Input:
				return "Input"
			case Operation.Output:
				return "Output"
			case Operation.Halt:
				return "Halt"
			case Operation.Skipcond:
				return "Skipcond"
			case Operation.Jump:
				return "Jump"
			case Operation.Clear:
				return "Clear"
			case Operation.AddI:
				return "AddI"
			case Operation.JumpI:
				return "JumpI"
			case Operation.LoadI:
				return "LoadI"
			case Operation.StoreI:
				return "StoreI"
			case Operation.LoadA:
				return "LoadA"


class Lable:
	...

class Var:
	def __init__(self, name: str) -> None:
		self.name = name
	def __repr__(self) -> str:
	    return f"Var('{self.name}')"

class Constant:
    def __init__(self, val: int) -> None:
        self.val = val
    def __repr__(self):
        return f"Constant({self.val})"

def stmt_to_ops(stmt) -> list[(Operation, int | Lable | Var | Constant)]:
	ops = []
	def bin_op(op: ast.BinOp):
		assert isinstance(op.left, ast.Constant)
		assert isinstance(op.right, ast.Constant)
		o = []
		o.append((Operation.Load, Constant(op.left.value)))
		if isinstance(op.op, ast.Add):
			o.append((Operation.Add, Constant(op.right.value)))
		elif isinstance(op.op, ast.Sub):
			o.append((Operation.Subt, Constant(op.right.value)))
		else:
			raise ValueError("Invalid op")
		print(o)
		return o


	if isinstance(statement, ast.Assign):
		assert isinstance(statement.targets[0].ctx, ast.Store)
		o = []
		o.extend(bin_op(statement.value))
		o.append((Operation.Store, Var(statement.targets[0].id)))
		print(o)
		ops.extend(o)
	elif isinstance(statement, ast.Expr):
		print(statement.value)
	else:
		raise ValueError(f"Invalid statment: {statement}")
	return ops
	
for statement in at.body:
	code.extend(stmt_to_ops(statement))
