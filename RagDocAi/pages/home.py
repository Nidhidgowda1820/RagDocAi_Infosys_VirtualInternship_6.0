import reflex as rx
from RagDocAi.components.navbar import navbar
from RagDocAi.components.hero import hero
from RagDocAi.components.footer import footer


def home():
    return rx.vstack(
        navbar(),
        hero(),
        about_section(),
        project_highlights(),
        footer(),
    )


def about_section():
    return rx.box(
        rx.vstack(
            rx.heading("About This Project", size="6", color="#F9FAFB", font_weight="800"),
            rx.text(
                "AI Based Document Search and Knowledge Retrieval with Conversational Interface is a modern knowledge assistant "
                "designed to make enterprise data discovery fast, accurate, and trustworthy.",
                color="#D1D5DB",
                font_size="17px",
                max_width="720px",
                text_align="center",
                margin_top="16px",
                margin_bottom="32px",
                line_height="1.8",
            ),
            rx.hstack(
                info_card("Developer", "Nidhi D Gowda", "user"),
                info_card("Project", "AI Document Search & Knowledge Retrieval", "layers"),
                info_card("Interface", "Conversational Q&A", "message-circle"),
                spacing="8",
                wrap="wrap",
                justify="center",
            ),
            width="100%",
            align="center",
            padding_bottom="20px",
        ),
        width="100%",
        background="linear-gradient(180deg, #111827 0%, #1F2937 100%)",
        padding="60px 24px",
        border_top="1px solid rgba(255,255,255,0.08)",
        border_bottom="1px solid rgba(255,255,255,0.08)",
    )


def project_highlights():
    return rx.box(
        rx.vstack(
            rx.heading("Tools & Technologies", size="6", color="#F9FAFB", font_weight="800", margin_bottom="20px"),
            rx.hstack(
                tech_card("Frontend", "Reflex", "#5dd9c1"),
                tech_card("Backend", "Python + LangChain", "#7fb9d7"),
                tech_card("Embeddings", "Sentence-Transformers", "#7bc3a4"),
                tech_card("Vector Store", "ChromaDB", "#b58c4a"),
                tech_card("LLM", "Groq LLaMA 3.1", "#8c99b4"),
                spacing="5",
                wrap="wrap",
                justify="center",
            ),
            rx.text(
                "The system ingests documents, extracts knowledge, stores semantic embeddings, and returns accurate answers through an elegant conversational interface.",
                color="#c2d4e8",
                font_size="16px",
                max_width="780px",
                text_align="center",
                margin_top="28px",
                line_height="1.75",
            ),
            width="100%",
            align="center",
        ),
        width="100%",
        background="#111827",
        padding="60px 24px",
    )


def info_card(title: str, value: str, icon_tag: str):
    return rx.box(
        rx.vstack(
            rx.box(
                rx.icon(tag=icon_tag, size=24, color="white"),
                padding="12px",
                background="linear-gradient(135deg, #5dd9c1, #7f9ed1)",
                border_radius="14px",
            ),
            rx.text(title, font_weight="700", color="#F9FAFB", margin_top="16px"),
            rx.text(value, color="#D1D5DB", font_size="15px", margin_top="10px", text_align="center"),
            align="center",
            padding="28px",
            width="260px",
        ),
        background="#1F2937",
        border_radius="24px",
        border="1px solid rgba(255,255,255,0.08)",
        box_shadow="0 28px 100px -72px rgba(0, 0, 0, 0.45)",
        transition="all 0.3s ease",
        _hover={"transform": "translateY(-4px)", "box_shadow": "0 24px 82px -38px rgba(93, 217, 193, 0.16)"},
    )


def tech_card(title: str, description: str, accent: str):
    return rx.box(
        rx.vstack(
            rx.text(title, font_weight="700", font_size="18px", color="#F9FAFB"),
            rx.text(description, color="#D1D5DB", font_size="15px", margin_top="10px"),
            align="start",
            padding="26px",
            width="220px",
        ),
        background="#273449",
        border_radius="24px",
        border="1px solid rgba(255,255,255,0.08)",
        box_shadow="0 24px 80px -64px rgba(0, 0, 0, 0.45)",
        style={"border_left": f"4px solid {accent}"},
    )

