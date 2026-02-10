from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db

class URL(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    long_url:so.Mapped[str] = so.mapped_column(sa.String(500),nullable=False )
    short_url:so.Mapped[str] = so.mapped_column(sa.String(16),unique=True,index=True,nullable=False)

    def __repr__(self):
        return '<Url:  {}>'.format(self.long_url)