# Lighthouse technical audit

Measured: 2026-12-21T19:44:25.586Z. Lighthouse 13.5.0, Chrome 158.0.8127.88.

Target: https://tierheilpraxis-jessican.de/. Real production requests with standard Lighthouse simulated mobile/desktop throttling.

Completed: 24/24 Lighthouse measurements, 24/24 cookie/storage/network audits.

| Page | Profile | Performance | Accessibility | Best practices | SEO | FCP (s) | LCP (s) | CLS | TBT (ms) | Bytes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| / | mobile | 100 | 100 | 100 | 100 | 1.21 | 1.51 | 0.004 | 0 | 288007 |
| / | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.41 | 0.000 | 0 | 263744 |
| /behandlung/vorgehen/ | mobile | 100 | 100 | 100 | 100 | 1.21 | 1.51 | 0.004 | 0 | 133126 |
| /behandlung/vorgehen/ | desktop | 100 | 100 | 100 | 100 | 0.37 | 0.45 | 0.001 | 0 | 202982 |
| /kurse/ | mobile | 99 | 100 | 100 | 100 | 1.23 | 1.83 | 0.000 | 0 | 237022 |
| /kurse/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.45 | 0.000 | 0 | 274055 |
| /pages/blog/ | mobile | 100 | 100 | 100 | 100 | 1.34 | 1.64 | 0.001 | 44 | 161069 |
| /pages/blog/ | desktop | 100 | 100 | 100 | 100 | 0.33 | 0.45 | 0.001 | 0 | 243969 |
| /about/ | mobile | 99 | 100 | 100 | 100 | 1.20 | 1.80 | 0.000 | 0 | 241795 |
| /about/ | desktop | 100 | 100 | 100 | 100 | 0.33 | 0.53 | 0.000 | 0 | 388037 |
| /contact/ | mobile | 100 | 100 | 100 | 100 | 1.04 | 1.49 | 0.046 | 0 | 137978 |
| /contact/ | desktop | 100 | 100 | 100 | 100 | 0.30 | 0.42 | 0.000 | 0 | 195829 |
| /elemente/ | mobile | 100 | 100 | 100 | 100 | 1.10 | 1.40 | 0.000 | 0 | 96019 |
| /elemente/ | desktop | 100 | 100 | 100 | 100 | 0.34 | 0.38 | 0.000 | 0 | 95829 |
| /elemente/hund/ | mobile | 100 | 100 | 100 | 100 | 0.95 | 1.40 | 0.000 | 0 | 496181 |
| /elemente/hund/ | desktop | 100 | 100 | 100 | 100 | 0.24 | 0.32 | 0.000 | 0 | 496153 |
| /elemente/holz/ | mobile | 100 | 100 | 100 | 100 | 1.10 | 1.40 | 0.000 | 0 | 364258 |
| /elemente/holz/ | desktop | 100 | 100 | 100 | 100 | 0.30 | 0.38 | 0.000 | 0 | 202652 |
| /quiz/ | mobile | 100 | 100 | 100 | 100 | 1.09 | 1.24 | 0.000 | 0 | 100587 |
| /quiz/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.33 | 0.007 | 0 | 100520 |
| /quiz/hund/ | mobile | 100 | 100 | 100 | 100 | 1.09 | 1.35 | 0.000 | 0 | 102059 |
| /quiz/hund/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.33 | 0.000 | 0 | 102001 |
| /pages/blog/hund-arthrose/ | mobile | 100 | 100 | 100 | 100 | 1.10 | 1.55 | 0.001 | 0 | 212083 |
| /pages/blog/hund-arthrose/ | desktop | 100 | 100 | 100 | 100 | 0.33 | 0.49 | 0.000 | 0 | 369754 |

Scores are lab measurements, not real-user Core Web Vitals. Performance varies between runs; repeated runs use the median. A deliberate noindex directive can lower the SEO score.

## Cookies, storage and external requests

Technical checks passed: 24/24.

Each page/profile starts in a fresh browser context and is scrolled to load lazy resources. Cookie names and storage keys are recorded without their values. Forms are not submitted; outgoing social links are not opened. HTTP cache headers describe browser caching and do not imply cookie use. These checks do not decide legal consent requirements.

