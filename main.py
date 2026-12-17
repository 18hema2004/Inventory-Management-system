from fastapi import FastAPI,Form,Request
from pydantic import BaseModel, Field
from fastapi.responses import FileResponse,RedirectResponse
from fastapi.templating import Jinja2Templates
import pymysql

app=FastAPI()
templates=Jinja2Templates(directory="frontend")

class product(BaseModel):
    product_name:str
    Category:str
    Brand:str
    Quantity:int=Field(gt=0)
    unit_price:float=Field(gt=0)
    Supplier:str
    Expiry_date:str

def getConnection():
    return pymysql.connect(host="localhost",user="root",password="mysql1874",database="python",cursorclass=pymysql.cursors.DictCursor)

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

@app.post("/add_product")
def add_product(product_name:str=Form(...),
    Category:str=Form(...),
    Brand:str=Form(...),
    Quantity:int=Form(...,gt=0),
    unit_price:float=Form(...,gt=0),
    Supplier:str=Form(...),
    Expiry_date:str=Form(...)):

    con=getConnection()
    c=con.cursor()
    pd=product(product_name=product_name,Category=Category,Brand=Brand,Quantity=Quantity,unit_price=unit_price,Supplier=Supplier,Expiry_date=Expiry_date)
    q="insert into product(product_name,Category,Brand,Quantity,unit_price,Supplier,Expiry_date) values(%s,%s,%s,%s,%s,%s,%s)"
    v=(pd.product_name,pd.Category,pd.Brand,pd.Quantity,pd.unit_price,pd.Supplier,pd.Expiry_date)
    c.execute(q,v)
    con.commit()
    return RedirectResponse(url='/view',status_code=303)

@app.get("/products")
def view(request:Request):
    con=getConnection()
    c=con.cursor()
    q="select * from product"
    c.execute(q)
    pd=c.fetchall()
    return templates.TemplateResponse(request=request,name='view.html',context={'product':pd})

@app.post("/delete_product/{id}")
def delete(id:int):
    con=getConnection()
    c=con.cursor()
    q="delete from product where id=%s"
    c.execute(q,(id,))
    con.commit()
    return RedirectResponse(url='/products',status_code=303)

@app.get("/edit_product/{id}")
def edit(request:Request,id:int):
    con=getConnection()
    c=con.cursor()
    q="select * from product where id=%s"
    c.execute(q,(id,))
    pd=c.fetchone()
    return templates.TemplateResponse(request=request,name='edit.html',context={'product':pd})

@app.post("/update_product/{id}")
def update(id:int,product_name:str=Form(...),
    Category:str=Form(...),
    Brand:str=Form(...),
    Quantity:int=Form(...,gt=0),
    unit_price:float=Form(...,gt=0),
    Supplier:str=Form(...),
    Expiry_date:str=Form(...)):
    
    con=getConnection()
    c=con.cursor()
    pd=product(product_name=product_name,Category=Category,Brand=Brand,Quantity=Quantity,unit_price=unit_price,Supplier=Supplier,Expiry_date=Expiry_date)
    q="update product set product_name=%s,Category=%s,Brand=%s,Quantity=%s,unit_price=%s,Supplier=%s,Expiry_date=%s where id=%s"
    v=(pd.product_name,pd.Category,pd.Brand,pd.Quantity,pd.unit_price,pd.Supplier,pd.Expiry_date,id)
    c.execute(q,v)
    con.commit()
    return RedirectResponse(url='/products',status_code=303)