"""Invoice aging/dispute organizer. Local records only: it never contacts
anyone and is not legal advice or a collection service."""
from datetime import date
from xml.sax.saxutils import escape

BUCKETS = ["current", "1-30", "31-60", "61-90", "90+"]

def demo_input():
    return {"reference_date": "2026-12-18", "currency": "BRL", "invoices": [
        {"id": "INV-1042", "client": "Café Aurora (fictional)", "amount": 3200, "due_date": "2026-12-28", "status": "open", "dispute_reason": "", "last_contact": "2026-12-10"},
        {"id": "INV-1037", "client": "Hotel Serra (fictional)", "amount": 5400, "due_date": "2026-11-25", "status": "open", "dispute_reason": "", "last_contact": "2026-12-05"},
        {"id": "INV-1029", "client": "Clínica Vita (fictional)", "amount": 7800, "due_date": "2026-10-30", "status": "disputed", "dispute_reason": "quantity mismatch claimed", "last_contact": "2026-11-20"},
        {"id": "INV-1018", "client": "Escola Girassol (fictional)", "amount": 2100, "due_date": "2026-09-15", "status": "open", "dispute_reason": "", "last_contact": "2026-10-01"},
        {"id": "INV-1004", "client": "Restaurante Brasa (fictional)", "amount": 9600, "due_date": "2026-07-20", "status": "disputed", "dispute_reason": "service quality claimed", "last_contact": "2026-09-12"},
        {"id": "INV-1040", "client": "Café Aurora (fictional)", "amount": 1800, "due_date": "2026-12-01", "status": "paid", "dispute_reason": "", "last_contact": "2026-12-02"},
    ]}

def bucket_for(days_overdue):
    if days_overdue <= 0:
        return "current"
    if days_overdue <= 30:
        return "1-30"
    if days_overdue <= 60:
        return "31-60"
    if days_overdue <= 90:
        return "61-90"
    return "90+"

def next_step(inv, days_overdue):
    if inv["status"] == "disputed":
        return "evidence_pack" if days_overdue <= 90 else "professional_advice"
    if days_overdue <= 0:
        return "confirm_receipt"
    if days_overdue <= 30:
        return "friendly_reminder"
    if days_overdue <= 60:
        return "formal_notice"
    if days_overdue <= 90:
        return "negotiate_plan"
    return "professional_advice"

def analyze(data):
    if not isinstance(data, dict) or not data.get("invoices"):
        raise ValueError("input needs a non-empty invoices list")
    try:
        ref = date.fromisoformat(data.get("reference_date", "2026-12-18"))
    except ValueError:
        raise ValueError("reference_date must be YYYY-MM-DD")
    cur = data.get("currency", "BRL")
    buckets = {b: {"amount": 0.0, "count": 0} for b in BUCKETS}
    rows, open_total, overdue_total, disputed_total = [], 0.0, 0.0, 0.0
    weighted_days, weighted_amt = 0.0, 0.0
    for inv in data["invoices"]:
        amount = float(inv.get("amount", 0))
        status = inv.get("status", "open")
        if amount < 0 or status not in ("open", "disputed", "paid"):
            raise ValueError(f"invoice {inv.get('id')}: amount >= 0 and status open/disputed/paid")
        try:
            due = date.fromisoformat(inv["due_date"])
        except (KeyError, ValueError):
            raise ValueError(f"invoice {inv.get('id')}: due_date must be YYYY-MM-DD")
        days = (ref - due).days
        if status != "paid":
            b = bucket_for(days)
            buckets[b]["amount"] += amount
            buckets[b]["count"] += 1
            open_total += amount
            if days > 0:
                overdue_total += amount
                weighted_days += amount * days
                weighted_amt += amount
            if status == "disputed":
                disputed_total += amount
        rows.append({**inv, "amount": amount, "days_overdue": max(days, 0),
                     "bucket": bucket_for(days) if status != "paid" else "paid",
                     "next_step": next_step(inv, days) if status != "paid" else "confirm_receipt",
                     "priority": amount * max(days, 1) if status != "paid" else 0})
    rows.sort(key=lambda r: -r["priority"])
    max_bucket = max((v["amount"] for v in buckets.values()), default=1) or 1
    items = [{"label": f"{b} days" if b != "current" else "current",
              "tag_key": "current" if b == "current" else "open",
              "value": f"{cur} {buckets[b]['amount']:,.0f}",
              "note": f"{buckets[b]['count']} invoice(s)",
              "pct": round(buckets[b]["amount"] / max_bucket * 100, 1)} for b in BUCKETS]
    wavg = weighted_days / weighted_amt if weighted_amt else 0.0
    actions = []
    for r in rows:
        if r["status"] != "paid" and r["next_step"] not in actions:
            actions.append(r["next_step"])
    summary = (f"{len(rows)} invoices · open {cur} {open_total:,.0f} · overdue {cur} {overdue_total:,.0f} "
               f"· disputed {cur} {disputed_total:,.0f} · weighted age {wavg:.0f} days")
    return {"kpis": [{"label_key": "k_open", "value": f"{cur} {open_total:,.0f}"},
                     {"label_key": "k_overdue", "value": f"{cur} {overdue_total:,.0f}"},
                     {"label_key": "k_disputed", "value": f"{cur} {disputed_total:,.0f}"},
                     {"label_key": "k_age", "value": f"{wavg:.0f}"}],
            "items": items, "actions": actions, "summary": summary,
            "details": {"buckets": buckets, "invoices": rows}}

def chart_svg():
    r = analyze(demo_input())
    buckets = r["details"]["buckets"]
    maxv = max((v["amount"] for v in buckets.values()), default=1) or 1
    rows = []
    for i, b in enumerate(BUCKETS):
        y = 76 + i * 58
        w = buckets[b]["amount"] / maxv * 500
        rows.append(f'<text x="40" y="{y+22}" font-family="monospace" font-size="15" fill="#cbd5e1">{escape(b)}</text>'
                    f'<rect x="300" y="{y}" width="{w:.1f}" height="32" rx="9" fill="#f87171"/>'
                    f'<text x="{312+w:.1f}" y="{y+22}" font-family="monospace" font-size="15" font-weight="700" fill="#ffffff">BRL {buckets[b]["amount"]:,.0f}</text>')
    h = 120 + len(BUCKETS) * 58
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {h}" role="img" aria-label="ARA 1562 chart">\n'
            f'<rect width="880" height="{h}" fill="#0b0f16"/>'
            f'<text x="40" y="46" font-family="monospace" font-size="23" font-weight="700" fill="#f1f5f9">ARA 1562 — Invoice Dispute Tracker</text>\n'
            + "\n".join(rows) + "\n</svg>\n")
