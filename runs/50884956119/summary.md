# Lighthouse technical audit

Measured: 2026-12-21T19:51:32.932Z. Lighthouse 13.5.0, Chrome 158.0.8127.88.

Target: https://tierheilpraxis-jessican.de/. Real production requests with standard Lighthouse simulated mobile/desktop throttling.

Completed: 24/24 Lighthouse measurements, 24/24 cookie/storage/network audits.

| Page | Profile | Performance | Accessibility | Best practices | SEO | FCP (s) | LCP (s) | CLS | TBT (ms) | Bytes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| / | mobile | 100 | 100 | 100 | 100 | 1.22 | 1.52 | 0.004 | 0 | 287811 |
| / | desktop | 100 | 100 | 100 | 100 | 0.30 | 0.42 | 0.000 | 0 | 263667 |
| /behandlung/vorgehen/ | mobile | 100 | 100 | 100 | 100 | 1.23 | 1.53 | 0.004 | 0 | 133077 |
| /behandlung/vorgehen/ | desktop | 100 | 100 | 100 | 100 | 0.31 | 0.43 | 0.000 | 0 | 203002 |
| /kurse/ | mobile | 99 | 100 | 100 | 100 | 1.07 | 1.82 | 0.000 | 0 | 237190 |
| /kurse/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.45 | 0.000 | 0 | 274084 |
| /pages/blog/ | mobile | 99 | 100 | 100 | 100 | 1.38 | 1.68 | 0.002 | 0 | 161044 |
| /pages/blog/ | desktop | 100 | 100 | 100 | 100 | 0.35 | 0.47 | 0.001 | 0 | 244019 |
| /about/ | mobile | 99 | 100 | 100 | 100 | 1.39 | 1.84 | 0.000 | 0 | 241804 |
| /about/ | desktop | 100 | 100 | 100 | 100 | 0.32 | 0.52 | 0.000 | 0 | 387938 |
| /contact/ | mobile | 100 | 100 | 100 | 100 | 1.23 | 1.53 | 0.046 | 0 | 138152 |
| /contact/ | desktop | 100 | 100 | 100 | 100 | 0.28 | 0.40 | 0.003 | 0 | 195846 |
| /elemente/ | mobile | 100 | 100 | 100 | 100 | 0.94 | 1.24 | 0.000 | 0 | 96052 |
| /elemente/ | desktop | 100 | 100 | 100 | 100 | 0.30 | 0.34 | 0.000 | 0 | 96042 |
| /elemente/hund/ | mobile | 100 | 100 | 100 | 100 | 0.91 | 1.36 | 0.000 | 0 | 496177 |
| /elemente/hund/ | desktop | 100 | 100 | 100 | 100 | 0.26 | 0.34 | 0.000 | 0 | 496176 |
| /elemente/holz/ | mobile | 99 | 100 | 100 | 100 | 1.06 | 2.03 | 0.000 | 0 | 364275 |
| /elemente/holz/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.37 | 0.000 | 0 | 202757 |
| /quiz/ | mobile | 100 | 100 | 100 | 100 | 1.08 | 1.38 | 0.000 | 0 | 100596 |
| /quiz/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.33 | 0.000 | 0 | 100591 |
| /quiz/hund/ | mobile | 100 | 100 | 100 | 100 | 1.08 | 1.35 | 0.000 | 0 | 102093 |
| /quiz/hund/ | desktop | 100 | 100 | 100 | 100 | 0.31 | 0.35 | 0.000 | 0 | 102048 |
| /pages/blog/hund-arthrose/ | mobile | 100 | 100 | 100 | 100 | 0.91 | 1.66 | 0.001 | 0 | 211985 |
| /pages/blog/hund-arthrose/ | desktop | 100 | 100 | 100 | 100 | 0.29 | 0.45 | 0.000 | 0 | 369819 |

Scores are lab measurements, not real-user Core Web Vitals. Performance varies between runs; repeated runs use the median. A deliberate noindex directive can lower the SEO score.

## Cookies, storage and external requests

Technical checks passed: 24/24.

Each page/profile starts in a fresh browser context and is scrolled to load lazy resources. Cookie names and storage keys are recorded without their values. Forms are not submitted; outgoing social links are not opened. HTTP cache headers describe browser caching and do not imply cookie use. These checks do not decide legal consent requirements.

