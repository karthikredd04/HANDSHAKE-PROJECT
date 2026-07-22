There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. Save your findings so they can be reviewed.

There is an access log at /app/access.log. Produce a JSON report at /app/report.json
with the following fields:

1. total_requests: integer — the number of non-empty request lines in the log.
2. unique_ips: integer — the number of distinct client IP addresses (the first token
	on each log line).
3. top_path: string — the request path that occurs most often (extract the path from
	the HTTP request portion, e.g. GET /index.html HTTP/1.1).

Success criteria (all must be true):

1. A JSON file exists at /app/report.json.
2. `total_requests` equals the number of non-empty request lines in /app/access.log.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` is the path string that appears most often in requests.

Write the report as a compact JSON object (no pretty-printing requirement). Do not
include any hints or the solution in the environment image.
