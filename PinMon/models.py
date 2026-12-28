from pydantic import BaseModel, field_validator

class PincodeRequest(BaseModel):
    pincode: str
    # for pincode be exactly 6 digits
    @field_validator("pincode")
    @classmethod
    def validate_pincode(cls, value):
        if len(value) != 6 or not value.isdigit():
            raise ValueError("Pincode must be exactly 6 digits only")
        return value


class LocationResponse(BaseModel):
    pincode:str
    city: str
    state: str
    district: str

#for bulk at once in array or something

class BulkRequest(BaseModel):
    pincodes: list[str]

    @field_validator("pincodes")
    @classmethod
    def validate_pincodes(cls, values):
        if len(values)==0:
            raise ValueError("At least enter some sort of pincode")
        if len(values) > 20:
            raise ValueError("Maximum 20 pincodes allowed per request")

        for code in values:
            if len(code) != 6 or not code.isdigit():
                raise ValueError("Each pincode has to be 6 digits exactly")
        return values
    

class BulkResponse(BaseModel):
    status:str = "success"
    found: int
    not_found: int
    results: list[LocationResponse]
    missing: list[str]




