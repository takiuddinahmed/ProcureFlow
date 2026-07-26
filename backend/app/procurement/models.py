from locale import currency
from decimal import Decimal
from datetime import date
from typing import TYPE_CHECKING

from uuid import UUID
from app.shared.database import Base
from enum import StrEnum


from sqlalchemy import (
    CheckConstraint,
    Column,
    Date,
    ForeignKey,
    Index,
    Numeric,
    String,
    Text,
    text,
)

from sqlmodel import Field, Relationship

if TYPE_CHECKING:
    from app.users import User

class PurchaseRequestStatus(StrEnum):
    DRAFT = "draft"
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    REJECTED = "rejected"
    INTEGRATION_PENDING = "integration_pending"
    COMPLETED = "completed"
    FAILED = "failed"


class PurchaseRequest(Base, table=True):

    __tablename__ = "purchase_requests"

    __table_args__ = (
        CheckConstraint(
            "estimated_total >= 0",
            name="estimated_total_non_negative",
        ),
        CheckConstraint(
            "char_length(currency) = 3",
            name="currency_three_characters",
        ),
        CheckConstraint(
            "status IN "
            "('draft', 'pending_approval', 'approved', 'rejected', "
            "'integration_pending', 'completed', 'failed')",
            name="valid_status",
        ),
        Index(
            "ix_purchase_requests_requester_created",
            "requester_id",
            text("created_at DESC"),
        ),
        Index(
            "ix_purchase_requests_status_created",
            "status",
            text("created_at DESC"),
        ),
    )
    

    requester_id: UUID = Field(
        sa_column=Column(
            ForeignKey(
                "users.id",
                ondelete="RESTRICT",
                name="fk_purchase_requests_requester_id_users"
            ),
            nullable=False,
        )
    )

    title: str = Field(
        min_length=3, 
        max_length=255,
        nullable=False
    )

    department: str = Field(
        min_length=1,
        max_length=100,
        nullable=False,
        index=True
    )

    business_justification: str | None = Field(
        default=None,
        sa_column=Column(Text, nullable=True)
    )

    estimated_total: Decimal = Field(
        sa_column=Column(
            Numeric(14,2),
            nullable=False
        )
    )

    currency: str =Field(
        default="USD",
        sa_column=Column(
            String(3),
            nullable=False,
            server_default="USD"
        )
    )

    required_by: date | None = Field(
        default=None,
        sa_column=Column(Date, nullable=True),
    )

    status: PurchaseRequestStatus = Field(
        default=PurchaseRequestStatus.DRAFT,
        sa_column=Column(
            String(30),
            nullable=False,
            server_default=PurchaseRequestStatus.DRAFT.value,
        ),
    )

    version: int = Field(
        default=1,
        nullable=False,
        sa_column_kwargs={
            "server_default": "1",
        },
    )

    requester: "User" = Relationship(
        back_populates="purchase_requests",
    )

    items: list["PurchaseRequestItem"] = Relationship(
        back_populates="purchase_request",
        cascade_delete=True,
    )

    

class PurchaseRequestItem(Base, table=True):

    __tablename__ = "purchase_request_items"

    purchase_request_id: UUID = Field(
        sa_column=Column(
            ForeignKey(
                "purchase_requests.id",
                ondelete="CASCADE",
                name=(
                    "fk_purchase_request_items_"
                    "purchase_request_id_purchase_requests"
                ),
            ),
            nullable=False,
        ),
    )

    description: str = Field(
        min_length=1,
        max_length=500,
        nullable=False,
    )

    quantity: Decimal = Field(
        sa_column=Column(
            Numeric(12, 2),
            nullable=False,
        ),
    )

    estimated_unit_price: Decimal = Field(
        sa_column=Column(
            Numeric(14, 2),
            nullable=False,
        ),
    )

    purchase_request: PurchaseRequest = Relationship(
        back_populates="items",
    )

    @property
    def line_total(self) -> Decimal:
        return self.quantity * self.estimated_unit_price