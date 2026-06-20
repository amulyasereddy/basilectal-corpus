from pydantic import BaseModel
from typing import Optional

class CorpusItem(BaseModel):
    item_id: str
    source: str
    stratum: str
    raw_text: str
    clean_text: Optional[str] = None
    url: Optional[str] = None
    scraped_at: str
    lang_id: Optional[str] = None
    cmi: Optional[float] = None
    cmi_bucket: Optional[str] = None
    health_relevance_score: Optional[float] = None
    is_health_relevant: Optional[bool] = None
    feature_tags: Optional[dict] = None
    cline_score: Optional[float] = None
    cline_bin: Optional[str] = None
    deidentified_flag: Optional[bool] = None