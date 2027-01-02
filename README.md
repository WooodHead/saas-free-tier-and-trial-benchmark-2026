# 2026 SaaS Free Tier, Free Trial & Quote-Only Benchmark

Verified **2026-12-25** entry-model breakdown across **31,298 confirmed commercial software products** covering **24 categories** — answering whether founders in your category typically ship a free tier, a time-boxed free trial, or a quote-only enterprise tier.

- **Interactive free-tier vs trial table & CSV:** https://audit.windtask.com/free-vs-trial
- **Custom 25-competitor pricing & review pack ($20 one-time):** https://audit.windtask.com/free-vs-trial#order
- **Interactive pricing benchmark & payment fee calculator:** [Pricing Data](https://audit.windtask.com/pricing-data) · [Stripe vs MoR Fees](https://audit.windtask.com/payment-fees) · [Top 50 Directories](https://audit.windtask.com/directories)
- **Companion benchmarks (MIT):** [Free LLM APIs & Low-Cost VPS](https://github.com/WooodHead/free-llm-api-and-vps-2026-benchmark) · [Indie SaaS Pricing & Need-Tags](https://github.com/WooodHead/indie-saas-pricing-benchmark-2026) · [Stripe vs MoR Payment Fees CLI](https://github.com/WooodHead/saas-payment-stack-benchmark-2026) · [SaaS Growth Channels Planner](https://github.com/WooodHead/saas-growth-channels-2026-benchmark)

## Highlights (2026-12-25)

- **Highest free-tier adoption:** Open source (`62.2%`), API (`61.5%`), Developer tools (`56.7%`), AI (`52.8%`).
- **Highest quote-only enterprise share:** Security (`43.2%`), Open source (`40.7%`), Cloud (`36.3%`), Sales (`35.3%`).
- **Highest median starting prices:** Sales (`$19`), CRM (`$19`), SEO (`$19`) — roughly 2× API (`$9.99`) and Video (`$9.99`).
- **Highest free-trial adoption:** Email (`21.4%`), Analytics (`20.0%`), API (`19.4%`), CRM (`19.1%`).

## 24-Category Benchmark Table

Full CSV: [`data/category_entry_models_2026.csv`](data/category_entry_models_2026.csv) (products may appear in multiple categories and offer both a free tier and a quote-only enterprise tier).

| Category | Products | Median Start | Free Tier | Free Trial | Quote-Only |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Payments | 27,142 | `$12.00` | 45.5% | 16.2% | 25.3% |
| AI | 15,576 | `$10.00` | 52.8% | 17.8% | 27.7% |
| Automation | 13,032 | `$13.00` | 47.0% | 18.4% | 27.5% |
| API | 12,177 | `$9.99` | 61.5% | 19.4% | 25.9% |
| Marketing | 11,762 | `$15.00` | 42.6% | 17.2% | 26.4% |
| Customer support | 10,521 | `$15.00` | 43.4% | 18.0% | 31.5% |
| Analytics | 10,385 | `$12.99` | 47.9% | 20.0% | 31.2% |
| Sales | 10,208 | `$19.00` | 40.4% | 18.4% | 35.3% |
| CRM | 9,915 | `$19.00` | 41.8% | 19.1% | 31.0% |
| E-commerce | 8,654 | `$13.00` | 42.7% | 15.5% | 22.3% |
| Design | 8,273 | `$10.00` | 45.3% | 12.5% | 19.9% |
| Cloud | 8,095 | `$12.00` | 50.1% | 18.8% | 36.3% |
| Developer tools | 7,902 | `$10.00` | 56.7% | 16.2% | 25.7% |
| Video | 6,964 | `$9.99` | 46.3% | 14.7% | 20.0% |
| Email | 6,479 | `$15.00` | 46.0% | 21.4% | 28.5% |
| Hosting | 5,734 | `$10.00` | 51.7% | 16.0% | 29.5% |
| Search | 5,721 | `$15.00` | 45.6% | 15.2% | 24.3% |
| Monitoring | 4,778 | `$15.00` | 46.3% | 19.0% | 31.6% |
| Testing | 4,343 | `$12.00` | 49.6% | 14.2% | 23.9% |
| Database | 3,991 | `$10.00` | 51.4% | 17.4% | 29.6% |
| Privacy | 3,258 | `$12.00` | 45.4% | 15.8% | 31.6% |
| Security | 3,120 | `$12.00` | 49.3% | 17.8% | 43.2% |
| SEO | 2,542 | `$19.00` | 42.2% | 15.6% | 24.4% |
| Open source | 1,342 | `$9.90` | 62.2% | 17.3% | 40.7% |

## Quickstart CLI (Python 3, Zero Dependencies)

```bash
python3 scripts/check_entry_model.py --list
python3 scripts/check_entry_model.py --category "developer"
python3 scripts/check_entry_model.py --category "security"
```

## License

MIT — see [LICENSE](LICENSE).

*Tip: Benchmarking lean launch hosting costs too? Compare verified free LLM tiers and low-cost VPS plans at [FreeStack](https://credits.windsail.link/).*

## Live Data APIs & Remote MCP

- **MarketScope Remote MCP (2 free calls/day, no key)**: `claude mcp add --transport http marketscope https://marketscope.windseed.app/mcp` — query 31.6k commercial SaaS pricing pages, 475k+ digital products (52 stores) & app stores ([docs & $19 credit pack / $19/mo](https://marketscope.windseed.app/#pricing))
- **Remote MCP (free, no key)**: `https://mcp.windtask.com/mcp` ([docs](https://mcp.windtask.com/))
- **Bulk Pay-Per-Event API (Apify Store)**: [SaaS Pricing & Traffic Database (31k+ Tools, $4/1K)](https://apify.com/windseed/saas-pricing-traffic-intelligence) · [Digital Products Marketplace Intel ($2/1K)](https://apify.com/windseed/digital-products-marketplace-intel)
- **Instant Audit Pack & Databases (Dodo Payments)**: [Free SPF/DKIM/DMARC Check + 165-Check SEO & Email Audit Pack ($29)](https://audit.windtask.com/email-deliverability) · [500 Paid Micro-SaaS Database ($9)](https://windseed.app/niche-database?from=free-tier-benchmark)

> **Partner Disclosure:** Links below use tracked referral redirects on `windseed.app/go/`. We may earn a commission if you upgrade, at no extra cost to you.

- [Firecrawl — 10% off paid plans](https://windseed.app/go/firecrawl?from=free-tier-benchmark&surface=github&placement=readme) — extract SaaS pricing tiers, quotas, and trial limits cleanly.
- [Flare — 10-day free trial](https://windseed.app/go/flare?from=free-tier-benchmark&surface=github&placement=readme) — monitor trial onboarding exceptions and webhook timeouts.
- [Mailcoach — Pay per email sent](https://windseed.app/go/mailcoach?from=free-tier-benchmark&surface=github&placement=readme) — send trial-ending reminders and conversion drips at low volume cost.
