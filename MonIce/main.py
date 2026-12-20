from fastapi import FastAPI, HTTPException, Query
from models import MenuItem, MenuResponse
from data import menu_items

app = FastAPI(
    title="Moon Icecream menu API",
    description="Read only menu API for kiosk displays and mobile app"
)

# /menu -> path
# /menu?category=icecream -> path along with a query

@app.get("/")
def root():
    return{"message": "Welcome to the Moon Icecream Menu"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str | None = Query(None, description="Filter by the varieties of Ice-creams")):
    if category:
        filtered = [items for items in menu_items 
                    if items["category"] == category.lower()]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"No item found in category: {category}")
        return MenuResponse(count=len(filtered), items=filtered)
#if Category is there, write a list comprehension, give condition to it 
# if not then, 
    return MenuResponse(count=len(menu_items), items=menu_items)


@app.get("/menu/{items_id}", response_model=MenuItem)
def get_items(items_id: int):
    for item in menu_items:
        if item["id"] == items_id:
            return item
    raise HTTPException(status_code=404, detail=f"Menu items with this id{items_id} is not found!")



