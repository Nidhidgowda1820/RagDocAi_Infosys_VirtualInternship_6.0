import reflex as rx


def footer():
    return rx.box(
        rx.vstack(
            rx.text("AI Powered Document Search & Knowledge Retrieval", color="#F9FAFB", font_weight="700"),
            rx.text("Built by Nidhi D Gowda | Modern, secure, and enterprise-ready.", color="#D1D5DB", font_size="14px"),
            align="center",
            spacing="2"
        ),
        width="100%",
        padding="28px 20px",
        background="linear-gradient(90deg, #111827, #162b44)",
        box_shadow="0 20px 60px -30px rgba(0, 0, 0, 0.4)",
        margin_top="40px",
    )
