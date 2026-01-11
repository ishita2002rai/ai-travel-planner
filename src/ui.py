import gradio as gr
from src.graph import run_travel_planner


PASTEL_CSS = """
body {
    background: linear-gradient(135deg, #fdf1f7 0%, #eaf6ff 50%, #f3fff1 100%) !important;
    font-family: 'Inter', sans-serif;
}

#app-title {
    text-align: center;
    font-size: 40px;
    font-weight: 800;
    color: #2b2b2b;
    margin-top: 10px;
}

#app-subtitle {
    text-align: center;
    font-size: 16px;
    color: #5b5b5b;
    margin-bottom: 18px;
}

.pastel-card {
    background: rgba(255, 255, 255, 0.72);
    border: 1px solid rgba(255,255,255,0.35);
    box-shadow: 0 10px 30px rgba(0,0,0,0.06);
    border-radius: 22px;
    padding: 18px;
}

#banner {
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 10px 25px rgba(0,0,0,0.07);
}

.gr-button-primary {
    background: linear-gradient(90deg, #ffb6c1, #b8d8ff) !important;
    border: none !important;
    color: #2b2b2b !important;
    font-weight: 700 !important;
    border-radius: 14px !important;
    padding: 12px 18px !important;
}

.gr-button-secondary {
    border-radius: 14px !important;
}

textarea, input {
    border-radius: 14px !important;
    border: 1px solid rgba(0,0,0,0.08) !important;
}

#footer-note {
    text-align: center;
    color: #6b6b6b;
    font-size: 12px;
    margin-top: 10px;
}
"""


def ui_travel_planner(city: str, interests: str):
    if not city or not city.strip():
        return "❌ Please enter a city."

    if not interests or not interests.strip():
        return "❌ Please enter at least 1 interest (comma-separated)."

    return run_travel_planner(city, interests)


def build_ui():
    with gr.Blocks(css=PASTEL_CSS) as demo:
        # Header
        gr.Markdown(
            """
            <div id="app-title">AI Travel Itinerary Planner</div>
            <div id="app-subtitle">✨ Powered by LangGraph + Groq Llama-3</div>
            """
        )

        # Banner image
        gr.Markdown(
            """
            <div id="banner">
                <img src="https://images.unsplash.com/photo-1526772662000-3f88f10405ff?auto=format&fit=crop&w=1400&q=60"
                     style="width:100%; height:260px; object-fit:cover;">
            </div>
            """
        )

        gr.Row()

        with gr.Row():
            with gr.Column(scale=1):
                with gr.Group(elem_classes=["pastel-card"]):
                    gr.Markdown("### ✈️ Plan your day trip")
                    city = gr.Textbox(
                        label="City",
                        placeholder="e.g., Nashik",
                    )
                    interests = gr.Textbox(
                        label="Interests (comma-separated)",
                        placeholder="e.g., temples, trekking, lakes",
                    )

                    with gr.Row():
                        generate_btn = gr.Button("Generate itinerary ✨", variant="primary")
                        clear_btn = gr.Button("Clear", variant="secondary")

            with gr.Column(scale=1):
                with gr.Group(elem_classes=["pastel-card"]):
                    gr.Markdown("### 🗺️ Your itinerary")
                    output = gr.Textbox(
                        label="Generated Itinerary",
                        lines=16,
                        placeholder="Your plan will appear here…",
                    )

        generate_btn.click(
            fn=ui_travel_planner,
            inputs=[city, interests],
            outputs=[output],
        )

        clear_btn.click(
            fn=lambda: ("", "", ""),
            inputs=[],
            outputs=[city, interests, output],
        )

        gr.Markdown(
            """
            <div id="footer-note">
                Made with 💖 | LangGraph · LangChain · Groq API · Gradio
            </div>
            """
        )

    return demo
