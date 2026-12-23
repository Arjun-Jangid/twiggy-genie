from backend.app.database import Base
from sqlalchemy import Integer, Column, String, ForeignKey, Float, Boolean, JSON, Text, Numeric
from sqlalchemy.orm import relationship


class Restaurants(Base):
    __tablename__ = "restaurants"

    id = Column(String, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    city = Column(String(50), nullable=False)
    cuisine = Column(String(50), nullable=False)
    description = Column(Text, nullable=False)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    rating = Column(Float)
    open_hours = Column(String(20))
    is_open = Column(Boolean)
    price_band = Column(Integer)

    dishes = relationship("Dishes", back_populates="restaurant")


class Dishes(Base):
    __tablename__ = "dishes"

    id = Column(String, primary_key=True, index=True)
    restaurant_id = Column(String, ForeignKey("restaurants.id"), nullable=False)
    name = Column(String(100), nullable=False)
    veg_type = Column(String(10), nullable=False)
    jain_friendly = Column(Boolean, nullable=False)
    spice_level = Column(Integer)
    allergens = Column(JSON, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    prep_minutes = Column(Integer, nullable=False)
    rating = Column(Float)

    restaurant = relationship("Restaurants", back_populates="dishes")