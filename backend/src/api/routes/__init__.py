from src.api.routes.document_requests import router as doc_router
from src.api.routes.deadlines import router as deadline_router
from src.api.routes.material_lists import router as material_router
from src.api.routes.business_backgrounds import router as bg_router
from src.api.routes.legal_opinions import router as opinion_router
from src.api.routes.supplement_tasks import router as supplement_router
from src.api.routes.transfer_records import router as transfer_router
from src.api.routes.archive_directories import router as archive_router
from src.api.routes.calculations import router as calc_router, audit_router

__all__ = [
    "doc_router", "deadline_router", "material_router",
    "bg_router", "opinion_router", "supplement_router",
    "transfer_router", "archive_router", "calc_router", "audit_router"
]
