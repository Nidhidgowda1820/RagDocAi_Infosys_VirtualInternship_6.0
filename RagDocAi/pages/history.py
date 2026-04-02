import reflex as rx
from RagDocAi.components.navbar import navbar
from RagDocAi.states.rag_state import ChatState

def history():
    return rx.vstack(
        navbar(),

        rx.vstack(
            rx.hstack(
                rx.icon(tag="history", size=28, color="#5dd9c1"),
                rx.heading("Conversation History", size="7", color="#eef4ff", font_weight="800"),
                align="center",
                spacing="3",
                margin_bottom="20px"
            ),

            rx.cond(
                ChatState.history.length() == 0,
                rx.box(
                    rx.vstack(
                        rx.icon(tag="clock", size=48, color="#5dd9c1", margin_bottom="10px"),
                        rx.text("No chat history available.", font_weight="600", color="#D1D5DB", size="4"),
                        rx.text("Your past interactions will appear here.", color="#9CA3AF"),
                        align="center",
                        padding="60px",
                        border="2px dashed rgba(93, 217, 193, 0.25)",
                        border_radius="16px",
                        background="rgba(255,255,255,0.04)",
                        width="100%"
                    ),
                    width="100%"
                ),
                rx.vstack(
                    rx.foreach(
                        ChatState.history,
                        lambda item: history_card(item)
                    ),
                    
                    rx.hstack(
                        rx.button(
                            rx.icon(tag="trash-2", size=16),
                            "Clear History",
                            variant="outline",
                            size="3",
                            on_click=ChatState.clear_history,
                            style={"border_color": "rgba(255,255,255,0.18)", "color": "#D1D5DB", "background": "transparent"}
                        ),
                        rx.button(
                            rx.icon(tag="download", size=16),
                            "Download PDF",
                            size="3",
                            on_click=ChatState.download_chat,
                            background="linear-gradient(90deg, #5dd9c1, #b58c4a)",
                            color="white",
                            box_shadow="0 4px 14px rgba(93, 217, 193, 0.28)",
                        ),
                        spacing="4",
                        margin_top="30px",
                        justify="end",
                        width="100%"
                    ),
                    width="100%",
                    spacing="4"
                )
            ),
            width="100%",
            max_width="800px",
            margin="0 auto",
            padding="40px",
            background="linear-gradient(180deg, rgba(17,24,39,0.96), rgba(31,41,55,0.98))",
            border_radius="24px",
            box_shadow="0 18px 50px rgba(0, 0, 0, 0.45)",
            border="1px solid rgba(255,255,255,0.08)",
            margin_top="40px"
        ),

        width="100%",
        min_height="100vh",
        background="linear-gradient(180deg, #111827 0%, #1F2937 100%)",
        padding_bottom="60px",
        on_mount=ChatState.on_mount
    )

def history_card(item):
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon(tag="user", size=16, color="#5dd9c1"),
                rx.text(item.get("question", ""), font_weight="700", color="#eef4ff", size="3"),
                align="center",
                spacing="2",
                margin_bottom="10px"
            ),
            rx.box(
                rx.text(item.get("answer", ""), color="#D1D5DB", line_height="1.6", font_size="15px"),
                padding="16px",
                background="#1E2E48",
                border_radius="12px",
                border_left="4px solid #5dd9c1",
                width="100%",
                margin_bottom="10px"
            ),
            rx.cond(
                item.get("sources", "") != "",
                rx.hstack(
                    rx.badge(item.get("sources", ""), color_scheme="gray", variant="soft", radius="full"),
                    align="center",
                    margin_top="5px"
                )
            ),
            align="start",
            width="100%"
        ),
        padding="24px",
        background="#1F2937",
        border="1px solid rgba(255,255,255,0.08)",
        border_radius="16px",
        box_shadow="0 2px 10px rgba(0, 0, 0, 0.18)",
        width="100%",
        style={"_hover": {"box_shadow": "0 10px 15px -3px rgba(0,0,0,0.08)", "transform": "translateY(-1px)"}, "transition": "all 0.2s ease"}
    )
