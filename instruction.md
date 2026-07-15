Parse the Apache-style access log at /app/data/access.log and write a JSON summary to /app/report.json.

Each non-empty line starts with a client IP. The quoted request looks like "METHOD /path HTTP/version". Count every non-empty line as one request. Treat the first whitespace-separated field as the client IP. Treat the path token after the HTTP method inside the quoted request as the request path.

Write /app/report.json as a single JSON object with exactly these keys:
- "total_requests": integer
- "unique_ips": integer
- "top_path": string

Success criteria:
1. /app/report.json exists and is a JSON object whose keys are exactly total_requests, unique_ips, and top_path.
2. total_requests equals the number of non-empty lines in /app/data/access.log.
3. unique_ips equals the number of distinct client IP addresses in those lines.
4. top_path equals the request path that occurs most frequently among those lines.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
