import reflex as rx

def navbar():
    return rx.box(
        rx.hstack(
            rx.vstack(
                rx.hstack(
                    rx.icon(tag="layers", size=28, color="#b58c4a"),
                    rx.text(
                        "RagDocAI",
                        font_size="22px",
                        font_weight="800",
                        color="#F9FAFB",
                        letter_spacing="-0.5px",
                    ),
                    align="center",
                    spacing="2",
                ),
                rx.text(
                    "Talk to Your Documents with AI",
                    font_size="12px",
                    color="#9CA3AF",
                    font_weight="500",
                    margin_top="4px",
                ),
                align="start",
                spacing="1",
            ),
            rx.spacer(),
            rx.hstack(
                rx.link("Home", href="/", style={"_hover": {"color": "#F9FAFB", "transform": "scale(1.03)"}, "transition": "all 0.25s ease"}, font_weight="600", color="#D1D5DB"),
                rx.link("Upload", href="/upload", style={"_hover": {"color": "#F9FAFB", "transform": "scale(1.03)"}, "transition": "all 0.25s ease"}, font_weight="600", color="#D1D5DB"),
                rx.link("Chat", href="/chat", style={"_hover": {"color": "#F9FAFB", "transform": "scale(1.03)"}, "transition": "all 0.25s ease"}, font_weight="600", color="#D1D5DB"),
                rx.link("History", href="/history", style={"_hover": {"color": "#F9FAFB", "transform": "scale(1.03)"}, "transition": "all 0.25s ease"}, font_weight="600", color="#D1D5DB"),
                spacing="6",
            ),
            width="100%",
            padding_x="28px",
            padding_y="18px",
            max_width="1200px",
            margin="0 auto",
        ),
        width="100%",
        position="sticky",
        top="0",
        z_index="50",
        background="rgba(17, 24, 39, 0.96)",
        backdrop_filter="blur(18px)",
        border_bottom="1px solid rgba(255,255,255,0.08)",
        box_shadow="0 18px 50px -34px rgba(0, 0, 0, 0.35)",
    )
