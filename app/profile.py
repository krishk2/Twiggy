from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

City = Literal["Bengaluru", "Mumbai", "Delhi", "Hyderabad", "Chennai", "Pune"]
Allergen = Literal["egg", "gluten", "dairy", "shellfish", "peanut", "tree_nut", "soy"]


class Profile(BaseModel):
    model_config = ConfigDict(extra="forbid")
    diet: Literal["veg", "jain", "eggetarian", "nonveg"]
    allergens: list[Allergen]
    city: City
    budget: int = Field(default=500, gt=0, strict=True)
    address: str = Field(default="", max_length=300)

    latitude: float | None = Field(None, ge=-90, le=90)
    longitude: float | None = Field(None, ge=-180, le=180)

    @model_validator(mode="after")
    def paired_coordinates(self):
        if (self.latitude is None) != (self.longitude is None):
            raise ValueError("Provide both delivery coordinates")
        return self

    def allows(self, dish: dict) -> bool:
        if set(self.allergens).intersection(dish["allergens"]):
            return False
        match self.diet:
            case "jain":
                return dish["veg_type"] == "veg" and dish["jain_friendly"]
            case "veg":
                return dish["veg_type"] == "veg"
            case "eggetarian":
                return dish["veg_type"] in ("veg", "egg")
            case "nonveg":
                return True
