from __future__ import annotations

"""AccountabilityPair — two learners matched in week 1, same cohort, same
capstone deadline. Matching is done by an admin/mentor action, not learners
picking each other.
"""

from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class AccountabilityPair(Base):
    __tablename__ = "accountability_pairs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    cohort_id: Mapped[int] = mapped_column(
        ForeignKey("cohorts.id", ondelete="CASCADE"), nullable=False, index=True
    )
    user_a_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    user_b_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    matched_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )

    cohort: Mapped["Cohort"] = relationship("Cohort", back_populates="accountability_pairs")

    __table_args__ = (
        UniqueConstraint("user_a_id", "user_b_id", name="uq_accountability_pair_users"),
    )

    def __repr__(self) -> str:
        return f"<AccountabilityPair {self.user_a_id}<->{self.user_b_id}>"
