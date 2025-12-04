# job-search-automation-demo

## Project Overview

This project demonstrates techniques for exploring client-side rendering, session handling, and automated retrieval of publicly visible job listings from career-oriented web pages. It is intended **purely for educational and research purposes**, showcasing experimental methods for interacting with dynamic web content.

The code is deliberately:

- **Partially compiled**
- **Rate-limited**
- **Not optimized** for production use
- **Designed for demonstration only**

This repository is **not** intended to be used against any real-world platform, and it is **not a tool for bypassing security controls**.

## Disclaimer

This project is provided **solely for educational and informational purposes**.

- It **must not** be used for scraping, automating, or interacting with any platform in violation of its terms of service.
- The author **does not encourage or condone** the misuse of automation techniques.
- Any resemblance to real platforms or APIs is **coincidental**.
- Use of this code is **strictly at your own risk**.

## Technical Limitations

This project includes intentional restrictions:

- **Native compilation** - Critical modules are compiled to machine code (`.so` files) rather than distributed as Python source, raising the barrier for modification while acknowledging this is not cryptographic protection
- **Functional constraints** - Hard-coded limits and disabled features
- **Performance throttling** - Deliberate inefficiencies in implementation

These measures are designed to prevent direct production use while allowing conceptual exploration. The compilation provides deterrence against casual code inspection but should not be relied upon for protecting truly sensitive intellectual property.

## Intended Audience

- **Students** learning about HTTP session flows
- **Security researchers** analyzing client behaviors
- **Developers** experimenting with web automation concepts
- **Anyone** exploring dynamic content extraction in a controlled environment

## Quick Start
```bash
# Build (from project root)
docker build -t job-search-automation .

# Run
docker run -d -p 8000:8000 --name jobs-extractor --read-only --tmpfs /tmp job-search-automation
```

```bash
# JSON (default or explicit)
curl --location 'http://localhost:8000/jobs?company_url=https%3A%2F%2F<replace_with_job_carrier>%2Fjobs%2Fsearch%2F%3FcurrentJobId%3D4341333523%26f_C%3D875431%26geoId%3D92000000%26keywords%3D%26origin%3DCOMPANY_PAGE_JOBS_KEYWORD'

# Or force JSON
curl --location 'http://localhost:8000/jobs?company_url=https%3A%2F%2F<replace_with_job_carrier>%2Fjobs%2Fsearch%2F%3FcurrentJobId%3D4341333523%26f_C%3D875431%26geoId%3D92000000%26keywords%3D%26origin%3DCOMPANY_PAGE_JOBS_KEYWORD' \
--header 'Accept: application/json'

# Custom "toon" format
curl --location 'http://localhost:8000/jobs?company_url=https%3A%2F%2F<replace_with_job_carrier>%2Fjobs%2Fsearch%2F%3FcurrentJobId%3D4341333523%26f_C%3D875431%26geoId%3D92000000%26keywords%3D%26origin%3DCOMPANY_PAGE_JOBS_KEYWORD' \
--header 'Accept: application/x-toon'
```

## Example Output
```json
{
    "jobs": [
        {
            "job_id": "4289812930",
            "title": "Frontend developer - React",
            "company": {
                "name": "..."
            },
            "location": "北京市",
            "applications": "90 位申请者",
            "salary": null,
            "description": "Our communications platform offer...",
            "criteria": [
                {
                    "name": "职位级别",
                    "value": "初级"
                },
                ...
            ],
            "date_created": "2025-11-21T10:15:21.000Z"
        },
        ...
    ]
}
```

## License

Licensed under the **MIT License**. See the [`LICENSE`](LICENSE) file for details.