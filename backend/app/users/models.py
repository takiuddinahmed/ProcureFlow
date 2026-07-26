from sqlalchemy import CheckConstraint
from app.shared.database import Base
from enum import StrEnum

from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship

if TYPE_CHECKING:
    from app.procurement.models import PurchaseRequest

class UserRole(StrEnum):
    EMPLOYEE = "employee"
    MANAGET = "manager"
    FINANCE_ADMIN = "finance_admin"
    EXECUTIVE = "executive"


class User(Base, table=True):

    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN "
            "('employee', 'manager', 'finance_admin', 'executive')",
            name="valid_role"
        ),
    )


    email: str = Field(
        min_length=3,
        max_length=255,
        nullable=False,
        unique=True,
        index=True
    )

    name: str = Field(
        min_length=3,
        max_length=255,
        nullable=False,
        index=True
    )

    role: UserRole = Field(
        nullable=False
    )

    departmetn: str = Field(
        min_length=1,
        max_length=100,
        nullable=False,
        index=True
    )

    purchase_requests: list["PurchaseRequest"] = Relationship(
        back_populates="requester",
    )


