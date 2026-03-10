from fastapi import FastAPI,HTTPException
import uvicorn


app=FastAPI()

users = [
    {'id': 1, 'name': "Ali", 'year': 2005, 'address': 'Fergana'},
    {'id': 2, 'name': "Vali", 'year': 2004, 'address': 'Andijon'},
    {'id': 3, 'name': "Karim", 'year': 2003, 'address': 'Namangan'},
    {'id': 4, 'name': "Salim", 'year': 2002, 'address': 'Toshkent'},
    {'id': 5, 'name': "Sobir", 'year': 2001, 'address': 'Samarqand'}
]


@app.get("/")
def hello()->dict:
    return {"message: Hello World"}

@app.get("/users/{user_id}/")
def get_user(user_id: int)->dict:
    for user in users:
        if user.get('id')==user_id:
            return user
        
    raise HTTPException(status_code=404, detail="User not found")

@app.get("/users/{user_address}")
def get_user_address(user_address: str)->dict:
    for user in users:
        if user.get('address')==user_address:
            return user
        
    raise HTTPException(status_code=404, detail='User not found')

@app.get('/users/')
def get_users()->list[dict]:
    return users

if __name__=="__main__":
    uvicorn.run(app , port=8002)