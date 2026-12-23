---
description: "A load test shows how the system behaves before real customers do it for you: on salary day, during a campaign or after a report on television."
---

# Load testing

A **load test** shows how the system behaves before real customers do it for you: on salary day, during a campaign or after a report on television. It answers two questions: how much can it handle, and what happens when more arrives?

## Know your numbers

```
work in progress = checks per second × duration of a check
```

At 3 checks per second that take 4 seconds each, 12 checks are in the system at any moment. Every service, connection pool and outside partner must be able to handle that.

## Five tests

| Test | Shape | Shows |
|------|-------|-------|
| **Normal day** | Expected load for one hour | Basic speed |
| **Peak** | Two or three times the busiest hour | Reserve |
| **Sudden rise** | From normal to peak in one minute | Whether new machines come in time. Graphics machines often need several minutes |
| **Breaking point** | Increase until it fails | The limit, and **how** it fails |
| **Long run** | Normal load for a whole day | Memory leaks, full disks |

## A test with Locust

```python
import random
from pathlib import Path
from locust import HttpUser, constant_throughput, task

PHOTOS = [p.read_bytes() for p in Path("samples").glob("*.jpg")]   # real sizes, test people

class Customer(HttpUser):
    wait_time = constant_throughput(0.1)       # each user starts one check every 10 seconds

    @task
    def check(self):
        session = self.client.post("/v1/sessions", json={"flow": "account"}).json()["id"]
        for part in ("document", "selfie"):
            self.client.put(f"/v1/sessions/{session}/{part}", name=f"/v1/sessions/[id]/{part}",
                            data=random.choice(PHOTOS), headers={"Content-Type": "image/jpeg"})
        self.client.post(f"/v1/sessions/{session}/submit", name="/v1/sessions/[id]/submit")
```

`locust --headless -u 100 -r 10 -t 10m --host https://test.example.com` starts 100 users, which means 10 new checks per second.

## Make it realistic

- **Real photo sizes** and different documents. Tiny test images hide the most expensive steps. Use photos of test people, never of customers.
- **Slow networks.** Many customers upload for several seconds and keep connections open.
- **Arrivals that do not wait.** Real customers do not slow down because your server is slow.
- **Replace outside services** by a stand-in with realistic delay and errors. Never send test load to a government register.
- **Test the notifications** and the review queue as well.

## What to look at

| Value | Good sign |
|-------|-----------|
| **Slowest 5% and 1%** (p95, p99) | Stay within your limit. The average hides problems |
| **Errors** | None at peak. Beyond the limit a clear "try later" |
| **Queue length** | Goes back to zero after the peak |
| **Decisions** | The **same** results as without load. Time limits can silently change them |

The last row is special for eKYC: a system under pressure must never skip a check.

!!! success "Key takeaways"
    - Test the peak, the sudden rise and the breaking point.
    - Use real photo sizes and stand-ins for partners.
    - Check that decisions stay the same under load.

<div class="ek-next" markdown>
[GPU sizing](gpu-infrastructure.md)
[Performance](performance-optimization.md)
[High availability](high-availability.md)
[Monitoring](../05-onboarding-workflow/ekyc-monitoring-observability.md)
</div>
