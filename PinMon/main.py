from fastapi import FastAPI
from exceptions import (
    PinCodeNotFoundError,
    pincode_not_found_handler,
    InvalidPinCodeError,
    invalid_pinCode_handler
    
)

from data import pincode_db
from models import LocationResponse, BulkRequest, BulkResponse
app = FastAPI(
    title="Pincode lookup API",
    description="Auto track the city & state just from pincode"
)

#for custom exception handler
app.add_exception_handler(PinCodeNotFoundError, pincode_not_found_handler)
app.add_exception_handler(InvalidPinCodeError, pincode_not_found_handler)


@app.get("/")
def root():
    return{"message": "Pincode Alot API"}

@app.get("/pincode/{code}", response_model=LocationResponse)
def lookup_pincode(code:str):
    if len(code) != 6 or not code.isdigit():
        raise InvalidPinCodeError(code, "Must be exactly 6 digit")

    if code not in pincode_db:
        raise PinCodeNotFoundError(code)
    return pincode_db[code]

@app.post("/pincode/bulk", response_model=BulkResponse)
def bulk_lookup(request: BulkResponse):
    results = []
    missing = []
    for code in request.pincodes:
        if code in pincode_db:
            results.append(pincode_db[code])
        else:
            missing.append(code)

    return BulkResponse(
        found=len(results),
        not_found=len(missing),
        results=results,
        missing=missing
    )






