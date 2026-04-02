import reflex as rx
from RagDocAi.components.navbar import navbar
from RagDocAi.components.footer import footer


def about():
    return rx.vstack(
        navbar(),
        rx.box(
            rx.vstack(
                rx.heading("About This Project", size="6", color="#F9FAFB", font_weight="800"),
                rx.text(
                    "AI Based Document Search and Knowledge Retrieval with Conversational Interface "
                    "is crafted to make document intelligence accessible, secure, and business-ready.",
                    color="#D1D5DB",
                    font_size="17px",
                    max_width="760px",
                    text_align="center",
                    margin_top="16px",
                    margin_bottom="32px",
                    line_height="1.8",
                ),
                rx.hstack(
                    profile_card("Nidhi D Gowda", "Project Lead & Developer", "user-check"),
                    project_card("AI Document Search & Knowledge Retrieval", "Built for conversational access to document knowledge using modern retrieval and embedding workflows."),
                    spacing="8",
                    wrap="wrap",
                    justify="center",
                ),
                rx.divider(margin_y="40px", border_color="rgba(255, 255, 255, 0.08)"),
                rx.grid(
                    rx.vstack(
                        rx.heading("Core Capabilities", size="5", color="#F9FAFB"),
                        rx.text("• Semantic document search across PDF, text, and slides.", color="#D1D5DB"),
                        rx.text("• Conversational question answering with source-aware responses.", color="#D1D5DB"),
                        rx.text("• Secure local knowledge base using vector store retrieval.", color="#D1D5DB"),
                        rx.text("• Persistent chat history and seamless upload flow.", color="#D1D5DB"),
                        spacing="3",
                    ),
                    rx.vstack(
                        rx.heading("How It Works", size="5", color="#F9FAFB"),
                        rx.text("1. Upload documents to the secure knowledge base.", color="#D1D5DB"),
                        rx.text("2. Documents are parsed, chunked, and embedded.", color="#D1D5DB"),
                        rx.text("3. Embeddings are persisted in ChromaDB.", color="#D1D5DB"),
                        rx.text("4. User queries are answered with retrieved context.", color="#D1D5DB"),
                        spacing="3",
                    ),
                    template_columns="repeat(auto-fit, minmax(320px, 1fr))",
                    gap="7",
                    width="100%",
                ),
                rx.divider(margin_y="40px", border_color="rgba(255, 255, 255, 0.08)"),
                rx.vstack(
                    rx.heading("Tools & Tech Stack", size="5", color="#F9FAFB"),
                    rx.hstack(
                        stack_chip("Reflex"),
                        stack_chip("Python"),
                        stack_chip("LangChain"),
                        stack_chip("Groq LLaMA 3.1"),
                        stack_chip("ChromaDB"),
                        stack_chip("Sentence Transformers"),
                        wrap="wrap",
                        spacing="3",
                    ),
                    width="100%",
                    align="start",
                ),
                width="100%",
                align="center",
                spacing="5",
            ),
            width="100%",
            background="linear-gradient(180deg, #111827 0%, #1F2937 100%)",
            padding="60px 24px",
        ),
        footer(),
    )


def profile_card(name: str, title: str, icon_tag: str):
    return rx.box(
        rx.vstack(
            rx.box(
                rx.icon(tag=icon_tag, size=28, color="white"),
                padding="14px",
                background="linear-gradient(135deg, #5dd9c1, #7f9ed1)",
                border_radius="16px",
                margin_bottom="16px",
            ),
            rx.text(name, font_weight="800", font_size="20px", color="#F9FAFB", margin_top="8px"),
            rx.text(title, color="#D1D5DB", font_size="15px", margin_top="10px"),
            align="center",
            padding="28px",
        ),
        background="#1F2937",
        border_radius="28px",
        border="1px solid rgba(255,255,255,0.08)",
        box_shadow="0 24px 90px -52px rgba(0, 0, 0, 0.45)",
        width="340px",
        style={"_hover": {"transform": "translateY(-3px)", "box_shadow": "0 26px 70px -40px rgba(93, 217, 193, 0.18)"}, "transition": "all 0.3s ease"},
    )


def project_card(title: str, description: str):
    return rx.box(
        rx.vstack(
            rx.heading(title, size="5", color="#F9FAFB"),
            rx.text(description, color="#D1D5DB", font_size="15px", margin_top="12px"),
            align="start",
            padding="28px",
        ),
        background="#1F2937",
        border_radius="28px",
        border="1px solid rgba(255,255,255,0.08)",
        box_shadow="0 24px 80px -52px rgba(0, 0, 0, 0.45)",
        width="460px",
    )


def stack_chip(label: str):
    return rx.box(
        rx.text(label, color="#D1D5DB", font_weight="600"),
        padding="10px 16px",
        border_radius="999px",
        background="#273449",
        border="1px solid rgba(255,255,255,0.08)",
    )
