from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

City = Literal["Bengaluru", "Mumbai", "Delhi", "Hyderabad", "Chennai", "Pune"]
Allergen = Literal["egg", "gluten", "dairy", "shellfish", "peanut", "tree_nut", "soy"]


class Profile(BaseModel):
    model_config = ConfigDict(extra="forbid")
    diet: Literal["veg", "jain", "eggetarian", "nonveg"]
    allergens: list[Allergen]
    city: City
    budget: int = Field(default=500, gt=0, strict=True)
    address: str = Field(default="", max_length=300)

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
