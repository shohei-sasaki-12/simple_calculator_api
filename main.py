from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Union

def calc(op: str = "", a: float = 1.0, b: float = 1.0):
    if op == "add":
        ret = a + b
    elif op == "sub":
        ret = a - b
    elif op == "mul":
        ret = a * b
    elif op == "div":
        if b == 0:
            print("ゼロ除算です。")

            raise HTTPException(
                status_code=400,
                detail="zero division"
            )
        ret = a / b
    else:
        print("opが不正です。")
        
        raise HTTPException(
            status_code=400,
            detail="op is invalid"
        )
    
    return ret

def sign(op):
    if op == "add":
        return "+"
    elif op == "sub":
        return "-"
    elif op == "mul":
        return "*"
    elif op == "div":
        return "/"
    else:
        return "?"

app = FastAPI()

@app.get("/health")
async def root():
    print("リクエストを受信しました。")
    return {"status":"ok"}

@app.get("/calc")
async def get_calc(op: str = "", a: float = 1.0, b: float = 1.0):
    print("リクエストを受信しました。")

    ret = calc(op, a, b)
    print(f"計算結果：{a} {sign(op)} {b} = {ret}")
    return {"op": op, "a": a, "b": b, "result": ret}


class CalcElements(BaseModel):
    op: str
    a: float
    b: float
    ret: Union[float, None] = None

@app.post("/calc")
async def post_calc(ele: CalcElements):
    print("リクエストを受信しました。")

    ele.ret = calc(ele.op, ele.a, ele.b)
    print(f"計算結果：{ele.a} {sign(ele.op)} {ele.b} = {ele.ret}")
    return ele