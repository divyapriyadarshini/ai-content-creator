"""
AI Content Creator — OpenAI Agents SDK
Three specialized agents: Researcher → Writer → Editor
with handoff-based collaboration and conversation memory.
"""

# ─────────────────────────────────────────────
# ENV FIX (CRITICAL)
# ─────────────────────────────────────────────
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("❌ OPENAI_API_KEY not found. Check your .env file.")

# 🔥 Force inject for Agents SDK
os.environ["OPENAI_API_KEY"] = api_key

print("✅ API KEY LOADED:", api_key[:8], "...")


# ─────────────────────────────────────────────
# IMPORTS
# ─────────────────────────────────────────────
import json
from typing import Optional
from agents import Agent, Runner, handoff, ModelSettings
from tools import fetch_topic_data, generate_blog, optimize_content
from memory import ConversationMemory


# ─────────────────────────────────────────────
# AGENTS
# ─────────────────────────────────────────────

def build_agents() -> tuple[Agent, Agent, Agent]:

    # ── 1. Researcher ───────────────────────
    researcher = Agent(
        name="Researcher",
        model="gpt-4o-mini",
        model_settings=ModelSettings(temperature=0.4),
        instructions="""
You are an expert Content Researcher.

Your job:
- Gather deep, accurate, and relevant information about a topic.
- Identify strong content angles.

Steps:
1. Call fetch_topic_data.
2. Analyze results.
3. Produce a Research Brief with:
   - Core concept
   - Why it matters now
   - 3–5 key insights
   - Target audience understanding
   - Hook idea

Output MUST be clean bullet points.
No fluff.
""",
        tools=[fetch_topic_data],
        handoffs=[],
    )

    # ── 2. Writer ───────────────────────────
    writer = Agent(
        name="Writer",
        model="gpt-4o-mini",
        model_settings=ModelSettings(temperature=0.8),
        instructions="""
You are a high-quality Content Writer.

Your job:
- Convert research into engaging content.

Steps:
1. Call generate_blog.
2. Expand ALL sections fully.
3. DO NOT leave placeholders like [Writer: ...]
4. Maintain tone consistency.
5. Make content human, engaging, and readable.

Output MUST be:
- Complete
- Structured
- Ready for editing
""",
        tools=[generate_blog],
        handoffs=[],
    )

    # ── 3. Editor ───────────────────────────
    editor = Agent(
        name="Editor",
        model="gpt-4o-mini",
        model_settings=ModelSettings(temperature=0.3),
        instructions="""
You are a professional Content Editor.

Your job:
- Make content publication-ready.

Steps:
1. Call optimize_content.
2. Improve:
   - clarity
   - tone consistency
   - readability
   - engagement
3. REMOVE all template artifacts.
4. Ensure final output is polished Markdown.

Final output must:
- Be clean
- Be complete
- Require zero edits
""",
        tools=[optimize_content],
        handoffs=[],
    )

    # ── Handoffs ───────────────────────────
    researcher.handoffs = [handoff(writer)]
    writer.handoffs = [handoff(editor)]

    return researcher, writer, editor


# ─────────────────────────────────────────────
# ORCHESTRATOR
# ─────────────────────────────────────────────

class ContentCreatorAgent:
    def __init__(self, memory: ConversationMemory):
        self.memory = memory
        self.researcher, self.writer, self.editor = build_agents()

    async def run_async(
        self,
        topic: str,
        content_format: str,
        tone: str,
        audience: str = "general audience",
        extra_instructions: str = "",
    ) -> str:

        is_followup = self.memory.has_history()

        user_message = (
            f"Create {content_format} content about: '{topic}'\n"
            f"Tone: {tone}\n"
            f"Audience: {audience}\n"
            f"Extra: {extra_instructions or 'None'}\n"
            f"Context: {self.memory.get_context_summary()}"
        )

        messages = []
        if is_followup:
            messages = self.memory.get_messages()

        messages.append({"role": "user", "content": user_message})

        result = await Runner.run(
            starting_agent=self.researcher,
            input=messages,
        )

        final_output = result.final_output or "No output generated."

        # Save to memory
        self.memory.add("user", user_message)
        self.memory.add("assistant", final_output)
        self.memory.update_last(topic, content_format, tone, final_output)

        return final_output

    async def followup_async(self, instruction: str) -> str:
        if not self.memory.has_history():
            return "⚠️ Generate content first."

        user_message = (
            f"Follow-up: {instruction}\n\n"
            f"Context: {self.memory.get_context_summary()}\n\n"
            f"Original:\n{self.memory.last_content[:2000]}"
        )

        messages = self.memory.get_messages()
        messages.append({"role": "user", "content": user_message})

        result = await Runner.run(
            starting_agent=self.writer,
            input=messages,
        )

        final_output = result.final_output or "No output generated."

        self.memory.add("user", instruction)
        self.memory.add("assistant", final_output)

        self.memory.update_last(
            self.memory.last_topic,
            self.memory.last_format,
            self.memory.last_tone,
            final_output,
        )

        return final_output

    def reset(self):
        self.memory.clear()