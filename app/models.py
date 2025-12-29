from pydantic import BaseModel,HttpUrl 

class url_request(BaseModel):
    long_url:HttpUrl

class url_response(BaseModel):
    short_url:str