from pydantic import BaseModel

class tomato(BaseModel):
    filename : str
    prediction : str
    confidence : float