# NeuroMesh

## Neuro-symbolic multi-hazard reasoning engine

NeuroMesh combines a numerical sensor-fusion score with an explicit rule layer. It can recognize patterns such as rising temperature plus smoke plus falling air quality, then explain why an alert was raised instead of returning an unexplained probability.

The project is designed for disconnected emergency environments where a small edge device may need to make a cautious local decision.

```mermaid
flowchart TD
S[Sensor observations] --> F[Normalized fusion score]
F --> K[Symbolic hazard rules]
K --> E[Evidence explanation]
E --> A[Alert with confidence and severity]
```

## Run

```bash
python run.py
```

Creates `artifacts/hazard_alerts.json` and `artifacts/hazard_report.html`.

The sample readings are synthetic. This is not a certified fire, seismic, or medical alert system. Thresholds must be validated with domain experts, false alarms must be tested, and human emergency procedures must remain authoritative.

## License

MIT
