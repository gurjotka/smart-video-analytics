from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy.dialects.postgresql import JSONB

from shared.db import Base


class TrackedEvent(Base):
    __tablename__ = "tracked_events"

    id = Column(Integer, primary_key=True, index=True)

    track_id = Column(Integer, nullable=True)

    camera_id = Column(Integer, nullable=False)

    frame_number = Column(Integer, nullable=False)

    timestamp = Column(Float, nullable=False)

    class_id = Column(Integer, nullable=False)

    class_name = Column(String(100), nullable=False)

    confidence = Column(Float, nullable=False)

    bbox = Column(JSONB, nullable=False)