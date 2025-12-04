from enum import Enum
from typing import Sequence, Dict, Any
import logging

from .job_automation import extract_job
from .url_transformer import retrieve_job_urls
from toon import encode

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")

class OutputFormat(Enum):
    JSON = "json"
    TOON = "toon"

def _extract_job_safely(job_url: str) -> Dict[str, Any] | None:
    """Extract a single job with error isolation."""

    try:
        return extract_job(job_url=job_url)
    except Exception as exc:
        logging.warning(f"Failed to extract job from {job_url}: {exc}")
        
        return None


def _format_output(jobs: Sequence[Dict[str, Any]], fmt: OutputFormat) -> Any:
    """Centralize output formatting."""
    
    clean_jobs = [job for job in jobs if job is not None]

    payload = {"jobs": clean_jobs, "total_extracted": len(clean_jobs)}

    match fmt:
        case OutputFormat.JSON:
            return payload
        case OutputFormat.TOON:
            return encode(payload)
        case _:
            raise ValueError(f"Unsupported output format: {fmt}")


def extract_jobs(
    company_url: str,
    *,
    output_format: OutputFormat | str = OutputFormat.JSON
) -> Any:
    """
    Extract all jobs from a company's career page and return them in the desired format.

    Args:
        company_url: The base job search URL
        output_format: Desired output format (JSON by default)

    Returns:
        Dict (for JSON) or encoded TOON bytes/string
    """

    if isinstance(output_format, str):
        output_format = OutputFormat(output_format)

    logging.info(f"Starting job extraction for {company_url} (format={output_format.value})")

    job_urls = retrieve_job_urls(company_url)
    
    logging.info(f"Found {len(job_urls)} job URLs")

    if not job_urls:
        return _format_output([], output_format)

    jobs = [_extract_job_safely(url) for url in job_urls]

    result = _format_output(jobs, output_format)
    
    return result