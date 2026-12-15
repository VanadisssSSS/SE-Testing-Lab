"""Private HTTP adapter for the Sprint 1 fixed case."""

from flask import Flask, request
from pandapower.auxiliary import LoadflowNotConverged
from werkzeug.exceptions import BadRequest, RequestEntityTooLarge

from .case import CASE_ID, solve_case

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 4096


def error(code, message, status):
    return {"error": {"code": code, "message": message}}, status


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/simulate")
def simulate():
    if not request.is_json:
        return error("UNSUPPORTED_MEDIA_TYPE", "Send a JSON request body.", 415)
    try:
        payload = request.get_json()
    except BadRequest:
        return error("INVALID_INPUT", "The request body is not valid JSON.", 400)
    except RequestEntityTooLarge:
        return error("PAYLOAD_TOO_LARGE", "The JSON body exceeds 4096 bytes.", 413)

    if not isinstance(payload, dict) or payload.keys() != {"caseId"}:
        return error("INVALID_INPUT", "The request must contain only caseId.", 400)
    case_id = payload["caseId"]
    if not isinstance(case_id, str) or not case_id.strip():
        return error("INVALID_INPUT", "caseId must be a non-empty string.", 400)
    if case_id != CASE_ID:
        return error("UNKNOWN_CASE", "The requested case is unknown.", 404)

    try:
        return solve_case()
    except LoadflowNotConverged:
        return error("NOT_CONVERGED", "The power-flow calculation did not converge.", 422)
    except Exception:
        app.logger.exception("Power-flow calculation failed for %s", CASE_ID)
        return error("INTERNAL_ERROR", "The power-flow calculation failed.", 500)
