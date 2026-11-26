from fastapi import FastAPI

app = FastAPI(title="reports")

# Report routes are registered in a loop below, not with decorators.
REPORT_NAMES = ["daily-sales", "refunds", "stock-levels"]


def build_report(name: str) -> dict:
    return {"report": name, "rows": []}


def make_report_handler(name: str):
    def handler() -> dict:
        return build_report(name)

    return handler


for report_name in REPORT_NAMES:
    app.add_api_route(f"/reports/{report_name}", make_report_handler(report_name), methods=["GET"])


@app.get("/reports")
def list_reports() -> list[str]:
    return REPORT_NAMES


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}
