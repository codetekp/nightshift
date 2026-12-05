# NightShift notes

## 5 Dec: first look
- Incident: checkout unhealthy -> Place Order got 504 Gateway Timeout. Fix: docker restart checkout.
- Trap: a 40.4s trace was a 40s gap between two quick requests, not a slow service. Check bars, not total duration.
- Incident 2: checkout kept going unhealthy. Cause: memory 17.5/20 MB (87%), health check timed out after 1s. Fix: docker update --memory 80m for checkout and product-catalog.
