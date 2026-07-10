from pydantic import BaseModel, field_validator
# .github/workflows/dummy.yml

class BookBase(BaseModel):
    title: str
    author: str
    description: str
    year: int
    # year: int = 2024


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    description: str | None = None
    year: int | None = None

    @field_validator("title", "author", "description")
    def prevent_placeholder(cls, v):
        if isinstance(v, str) and v.lower() == "string":
            raise ValueError("Placeholder value 'string' is not allowed")
        return v


# class BookUpdate(BookUpdateModel):
#     pass


class BookCreate(BookBase):
    pass


class BookOut(BookUpdate):
    id: int

    model_config = {
        "from_attributes": True  # Equivalent of orm_mode=True in Pydantic v1
    }


class Book(BookBase):
    id: int

    class config:
        from_attribute = True

        # orm_mode =True  pydantic < 2.x
