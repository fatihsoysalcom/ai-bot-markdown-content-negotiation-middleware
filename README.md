# AI Bot Markdown Content Negotiation Middleware

This Python script demonstrates a lightweight HTTP server implementing content negotiation for AI bots. It inspects incoming HTTP Accept headers and serves clean Markdown instead of heavy HTML when requested by modern web scrapers and language models.

## Language

`python`

## How to Run

Run 'python server.py' in your terminal. Use 'curl http://localhost:8080/' for HTML and 'curl -H "Accept: text/markdown" http://localhost:8080/' for Markdown.

## Original Article

This example accompanies the Turkish article: [Web Sitemizi Ziyaret Eden 20.180 Botun Sırrı ve Markdown Talepleri](https://fatihsoysal.com/blog/web-sitemizi-ziyaret-eden-20-180-botun-sirri-ve-markdown-talepleri/).

## License

MIT — see [LICENSE](LICENSE).
