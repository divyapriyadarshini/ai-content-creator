import asyncio
import gradio as gr
from memory import ConversationMemory
from agents_config import ContentCreatorAgent


# ─── state ─────────────────────────────
memory = ConversationMemory(max_turns=10)
agent = ContentCreatorAgent(memory)


# ─── utils ─────────────────────────────

def format_content(text):
    words = len(text.split())
    reading_time = max(1, words // 200)
    meta = f"**{words} words • {reading_time} min read**"

    return f"{meta}\n\n---\n\n{text}"


# ─── handlers ──────────────────────────

def generate_content(topic, content_format, tone, audience, extra):
    if not topic.strip():
        return "Please enter a topic."

    loop = asyncio.new_event_loop()

    try:
        raw = loop.run_until_complete(
            agent.run_async(topic, content_format.lower(), tone, audience, extra)
        )
        result = format_content(raw)
    except Exception as e:
        result = f"Error: {str(e)}"
    finally:
        loop.close()

    return result


def send_followup(instruction):
    if not instruction.strip():
        return ""

    if not memory.has_history():
        return "Generate content first."

    loop = asyncio.new_event_loop()

    try:
        raw = loop.run_until_complete(agent.followup_async(instruction))
        result = format_content(raw)
    except Exception as e:
        result = f"Error: {str(e)}"
    finally:
        loop.close()

    return result


def clear_all():
    agent.reset()
    return "", ""


# ─── UI ───────────────────────────────

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:wght@500;600&display=swap');

body {
    background: #f6f6f8;
    font-family: 'Inter', sans-serif;
    color: #1f1f1f;
}

.gradio-container {
    max-width: 1200px !important;
    margin: auto;
}

/* panels */
.panel {
    background: #ffffff;
    border: 1px solid #e4e4e7;
    border-radius: 12px;
    padding: 1.5rem;
}

/* headings */
h1 {
    font-family: 'Playfair Display', serif;
    font-size: 32px;
    font-weight: 600;
}

h2 {
    font-size: 20px;
    font-weight: 600;
}

.subtext {
    color: #666;
    font-size: 14px;
    margin-bottom: 1rem;
}

/* inputs */
input, textarea {
    border-radius: 8px !important;
    border: 1px solid #ddd !important;
    padding: 10px !important;
}

/* dropdown fix */
select {
    padding: 8px 10px !important;
    height: 38px !important;
}

/* spacing fixes */
.gr-dropdown {
    margin-bottom: 10px !important;
}

label {
    font-size: 13px !important;
    margin-bottom: 4px !important;
}

/* buttons */
button {
    border-radius: 8px !important;
}

button.primary {
    background: #1f1f1f !important;
    color: white !important;
}

/* SCROLLABLE OUTPUT */
.output-box {
    background: #ffffff;
    border-radius: 12px;
    padding: 2rem;
    border: 1px solid #e4e4e7;

    font-family: 'Georgia', serif;
    line-height: 1.8;
    font-size: 17px;

    max-width: 720px;
    margin: auto;

    height: 600px;          /* fixed height */
    overflow-y: auto;       /* scroll enabled */
}

/* headings inside content */
.output-box h1, .output-box h2 {
    font-family: 'Playfair Display', serif;
    margin-top: 1.2em;
}
"""


with gr.Blocks(title="AI Content Creator") as demo:

    # HEADER
    gr.Markdown("# AI Content Creator")
    gr.Markdown("<div class='subtext'>Create high-quality content using a multi-agent pipeline.</div>")

    with gr.Row():

        # INPUT PANEL
        with gr.Column(scale=1, elem_classes="panel"):

            gr.Markdown("## Input")

            topic = gr.Textbox(label="Topic", placeholder="e.g. AI in healthcare")

            content_format = gr.Radio(
                ["Blog", "Social Media", "Newsletter", "YouTube Script"],
                value="Blog",
                label="Format"
            )

            tone = gr.Dropdown(
                ["Professional", "Casual", "Witty", "Inspirational", "Educational"],
                value="Professional",
                label="Tone"
            )

            audience = gr.Textbox(label="Audience", value="General audience")

            extra = gr.Textbox(label="Additional Instructions")

            generate_btn = gr.Button("Generate Draft", variant="primary")
            clear_btn = gr.Button("Clear")

        # OUTPUT PANEL
        with gr.Column(scale=2):

            gr.Markdown("## Output")

            output_box = gr.Markdown(
                "Your generated content will appear here.",
                elem_classes="output-box"
            )

            gr.Markdown("## Refine")

            followup_box = gr.Textbox(
                placeholder="e.g. shorten intro, make tone more professional"
            )

            send_btn = gr.Button("Update Content")


    # actions
    generate_btn.click(
        generate_content,
        inputs=[topic, content_format, tone, audience, extra],
        outputs=[output_box],
    )

    send_btn.click(
        send_followup,
        inputs=[followup_box],
        outputs=[output_box],
    )

    followup_box.submit(
        send_followup,
        inputs=[followup_box],
        outputs=[output_box],
    )

    clear_btn.click(
        clear_all,
        outputs=[output_box, followup_box],
    )


if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        css=CSS
    )