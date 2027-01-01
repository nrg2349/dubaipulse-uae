# DubaiPulse — Your Personal UAE AI Concierge

**Seven Emirates. One Warm Welcome.**  
Built by **Rahul Gokuldas Nair** for the **Create AI Agents Championship**.

DubaiPulse is an agentic AI travel companion covering all **7 Emirates of the UAE** — uniting live weather, live AED currency conversion, dynamic hour/day trip & layover planning, international visa/flight checklists, UAE driving licence (IDP) checks, official UAE safety advisories, and voice talk-back in **8 languages**.

---

## Clean 4-Tab Experience
1. **Ask & Plan** *(Default Home)* — Warm Royal Emirati Pearl & Sandstone concierge with inline text + microphone voice input/talk-back, 7-Emirate living landmark switcher, dynamic hour/day & airport layover planner, international visa/flight checklist, 52-country IDP driving-licence checker, Emirate-aware routes with follow-up memory, beverages + live Google Maps / Waze / Here WeGo links, live `AED ↔ USD/EUR/GBP/INR/SAR` conversion, and a calm `2×3` *While You're Here* essentials card + *Save 5% VAT* tip.
2. **Explore & Stay** — 320 UAE Attractions Catalog, 150 Nearby Eateries, Trip Wizard, 20h Layover Planner, Dubai Mall Deep Dive, Route & Map Navigator, and Flights & Booking.
3. **Safety & Essentials** — Live Gov Feeds & Offers, Friction Guide (Fines & Traps), Cultural Guardrails, Forex & Gold Souk Auditor, Group Expense Split, Safety Vault & Makani, and Zero-PII Data Governance.
4. **Partners & Vision** — Business model (`AED 99/mo` post-launch pilot; free during championship), fully loaded unit economics (`$0.16 USD` per successful task incl. failed runs & 4 hrs/mo human checking), Meta Muse-ready connector schema, and Wearable Health (*Phase 5 Preview*).

---

## Architecture & Reliability
- **5-Step Verified Fallback Search (`agent_engine.py`):**
  1. Search live orchestrated cache (`data/live_cache.json`) & verified UAE datasets (`320` spots, `150` eateries, `2,695` Q&As, official rules).
  2. Verify coverage & confidence.
  3. Trigger external live fallback **only if missing** — grounded **Gemini 2.0 Flash** (when `GEMINI_API_KEY` is configured) or zero-key live reference APIs.
  4. Attach source badge & freshness timestamp.
  5. Refuse to guess (*zero-hallucination guard*) and link to official UAE portals (`u.ae`, `icp.gov.ae`, `gdrfad.gov.ae`, `dubaipolice.gov.ae`).
- **Privacy:** Zero-PII ephemeral session architecture. Optional `GEMINI_API_KEY` is read strictly from `st.secrets`, environment variable, or in-memory sidebar input.
- **Verification:** `8/8` automated agentic tests pass (`test_agentic_features.py`), `23/23` real-world regression queries pass, `AppTest` smoke check returns `0` exceptions.

---

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this repo to GitHub.
2. Open [share.streamlit.io](https://share.streamlit.io), select branch `main` and main file `app.py`, and click **Deploy**.
3. *(Optional)* Add `GEMINI_API_KEY = "your-key"` under **App Settings → Secrets**.
