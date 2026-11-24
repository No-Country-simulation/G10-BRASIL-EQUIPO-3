from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.api_route("/health", methods=["GET", "HEAD"])
def verificar_saude():
    return {"status": "ok", "mensagem": "MediFlow API funcionando"}