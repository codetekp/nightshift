# NightShift notes

## 5 Dec: first look
- Incident: checkout unhealthy -> Place Order got 504 Gateway Timeout. Fix: docker restart checkout.
- Trap: a 40.4s trace was a 40s gap between two quick requests, not a slow service. Check bars, not total duration.
