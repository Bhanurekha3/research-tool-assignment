USE_LLM = False

def analyze_earnings_call(text: str):
    text_lower = text.lower()

    tone = "Neutral"
    confidence = "Medium"

    if any(word in text_lower for word in ["growth", "increase", "strong performance", "record revenue"]):
        tone = "Optimistic"
    elif any(word in text_lower for word in ["decline", "decrease", "loss", "weak demand"]):
        tone = "Cautious"

    positives = []
    concerns = []

    if "growth" in text_lower:
        positives.append({
            "point": "Company mentioned growth",
            "supporting_quote": "Growth referenced in the document."
        })

    if "increase" in text_lower:
        positives.append({
            "point": "Increase in performance metrics",
            "supporting_quote": "Increase referenced in the document."
        })

    if "decline" in text_lower:
        concerns.append({
            "point": "Company mentioned decline",
            "supporting_quote": "Decline referenced in the document."
        })

    if "loss" in text_lower:
        concerns.append({
            "point": "Company reported losses",
            "supporting_quote": "Loss referenced in the document."
        })

    if not positives:
        positives.append({
            "point": "No explicit positive indicators detected",
            "supporting_quote": "Not clearly mentioned in document."
        })

    if not concerns:
        concerns.append({
            "point": "No explicit concerns detected",
            "supporting_quote": "Not clearly mentioned in document."
        })

    return {
        "document_length": len(text),
        "management_tone": tone,
        "confidence_level": confidence,
        "key_positives": positives,
        "key_concerns": concerns,
        "forward_guidance": {
            "revenue": "Not mentioned in document",
            "margin": "Not mentioned in document",
            "capex": "Not mentioned in document"
        },
        "capacity_utilization": "Not mentioned in document",
        "growth_initiatives": [
            {
                "initiative": "Not clearly specified in document",
                "supporting_quote": "Not mentioned in document."
            }
        ]
    }
