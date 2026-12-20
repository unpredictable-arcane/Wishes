from pydantic import BaseModel
# BaseModel is the core class that Pydantic provides

class MenuItem(BaseModel):
    id:int
    name:str
    category:str
    description:str
    available:bool
# this is sort of suggestion which pydantic will take care of

class MenuResponse(BaseModel):
    status: str = "success"
    count: int
    items: list[MenuItem]
# To have the reponse standard everytime you send a response



