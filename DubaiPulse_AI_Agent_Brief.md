# AI Agent Brief: DubaiPulse — UAE Agentic AI Tourist Copilot

**Author:** Rahul Gokuldas Nair  
**Track / Goal:** Create AI Agents Championship (Live Agentic Architecture)

---

## 1. Problem Statement
Tourists visiting the UAE face fragmented travel information, extreme seasonal heat (40°C+), strict local laws and fines (photography/cybercrime, dress codes, VoIP restrictions, jaywalking), and multi-emirate transit differences (Dubai Nol vs. Abu Dhabi Hafilat, Salik vs. Darb tolls). Generic chatbots either hallucinate local regulations or fail to combine route, climate, budget, and legal context into one actionable answer.

---

## 2. Solution Overview: DubaiPulse
**DubaiPulse** is a tool-calling UAE AI tourist copilot covering all **7 Emirates**. Rather than relying on unconstrained LLM memory, it grounds every response in structured domain tools and curated UAE datasets.

### Current Foundation (Built & Validated)
- **7-Tool Domain Engine (`agent_engine.py`):**
  1. `WeatherShield` — Heat-index gating and outdoor-safety advisories.
  2. `TransitRouter` — Multi-modal routing (Metro, Taxi, Rental Car), Salik/Darb tolls, and shaded AC metro-bridge notes.
  3. `ComplianceTool` — Cultural, photography, drone, medication, and dress-code guardrails with statutory fine alerts.
  4. `BudgetOptimizer` — Budget-tier filtering and daily spend estimation.
  5. `LayoverPlanner` — 20-hour Visa-on-Arrival transit sprint itineraries for DXB and AUH.
  6. `FrictionResolver` — Real-world tourist trap shields (jaywalking AED 400, BOTIM VoIP, airport taxi queues, Gold Souk markup).
  7. `SecurityVault` — Zero-PII local session governance.
- **Curated Domain Data Layer:**
  - **320 UAE Attractions** across all 7 Emirates (`catalog_data.py`).
  - **150 Nearby Eateries** with dietary/vegetarian flags and pricing (`eateries_data.py`).
  - **2,695 UAE Tourist Q&A Rows** (`uae_tourist_qa_master.json`) covering visas, customs, dining, transit, and regulations.
- **Interfaces:**
  - Full multi-tab Python/Streamlit application (`app.py`) with interactive Folium/PyDeck maps, Forex/Gold auditor, group expense splitter, and Makani/999 SOS hub.
  - Lightweight single-file HTML/JS prototype with tool schemas and streaming-ready UI.

---

## 3. Target Live AI Agent Architecture (In Progress)
Moving from our current deterministic/hybrid tool router to a **full live production AI agent**:
- **Backend Orchestrator:** Secure server-side LLM agent loop (function/tool calling + streaming + multi-turn conversation state).
- **Grounded Retrieval (Hybrid Search + Tools):** Combining structured tool execution (catalog, eateries, tolls, compliance) with semantic retrieval over the 2,695-row Q&A corpus.
- **Live Data Hooks:** Real-time weather and event/venue status feeds with strict source attribution and zero hallucination on fines or prices.

---

## 4. Mentorship Focus Areas (For Sashikanta Lenka)
1. **End-to-End Live Agent Architecture:** Best practices for separating the LLM orchestrator, tool execution layer, and backend API securely for a competition-grade live demo.
2. **Data & Grounding Design:** Optimal way to structure our 2,695 Q&As + 320-spot catalog + 150 eateries (SQL/structured tools vs. vector RAG) to guarantee deterministic accuracy on legal/compliance facts.
3. **Production Readiness & Observability:** Tracing tool-calling chains, managing latency/cost, and demonstrating measurable agent reliability to judges.
