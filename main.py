import logging

from fastapi import FastAPI, Response, Request, HTTPException
from pydantic import HttpUrl
from automation.job_search import OutputFormat, extract_jobs

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")

app = FastAPI()

@app.get("/jobs")
async def process_company(
    request: Request,
    company_url: HttpUrl,
):
    """
    Extract job listings from a company career page.

    Query Params:
        company_url: str (required)

    Response format determined by Accept header:
        - Accept: application/json           → JSON (default)
        - Accept: application/x-toon         → Custom "toon" format
        - Accept: */* or not specified       → JSON
    """
    accept = request.headers.get("Accept", "application/json")

    if "application/x-toon" in accept:
        output_format = OutputFormat.TOON
        media_type = "application/x-toon"
    else:
        output_format = OutputFormat.JSON
        media_type = "application/json"

    try:
        result = extract_jobs(
            company_url=str(company_url),
            output_format=output_format
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to extract jobs!")

    if output_format == OutputFormat.JSON:
        return result
    else:
        return Response(
            content=result,
            media_type=media_type
        )