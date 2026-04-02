import reflex as rx

from RagDocAi.components.navbar import navbar
from RagDocAi.states.rag_state import ChatState

def chat() -> rx.Component:
    return rx.vstack(
        navbar(),

        rx.box(
            rx.vstack(
                # Header
                rx.hstack(
                rx.icon(tag="message-square", size=24, color="#5dd9c1"),
                rx.heading("Secure AI Assistant", size="6", color="#F9FAFB"),
                align="center",
                padding_y="20px",
                border_bottom="1px solid rgba(255,255,255,0.08)",
                ),

                # Chat Messages Area
                rx.box(
                    rx.vstack(
                        rx.cond(
                            ChatState.history.length() == 0,
                            rx.vstack(
                                rx.icon(tag="bot", size=48, color="#5dd9c1", margin_bottom="10px"),
                                rx.text("I am ready to answer questions based on your uploaded documents.", color="#D1D5DB", text_align="center"),
                                align="center",
                                justify="center",
                                height="100%",
                            )
                        ),
                        rx.foreach(
                            ChatState.history,
                            lambda item: message_pair(item)
                        ),
                        
                        rx.cond(
                            ChatState.is_loading,
                            rx.hstack(
                                rx.spinner(size="2", color="#5dd9c1"),
                                rx.text("Thinking...", color="#c2d4e8", font_size="14px", font_weight="500"),
                                padding="16px",
                                background="rgba(255,255,255,0.08)",
                                border_radius="16px 16px 16px 0",
                                box_shadow="0 4px 15px rgba(0, 0, 0, 0.14)",
                                align="center",
                                spacing="3",
                                margin_top="10px"
                            )
                        ),
                        width="100%",
                        spacing="4"
                    ),
                    width="100%",
                    flex="1",
                    overflow_y="auto",
                    padding_y="20px",
                    padding_x="10px",
                    style={"&::-webkit-scrollbar": {"width": "6px"}, "&::-webkit-scrollbar-thumb": {"background": "rgba(255,255,255,0.18)", "border_radius": "3px"}}
                ),

                # Input Area
                rx.form(
                    rx.box(
                        rx.hstack(
                            rx.input(
                                name="chat_input",
                                value=ChatState.question,
                                on_change=ChatState.set_question,
                                placeholder="Ask anything about your documents...",
                                width="100%",
                                size="3",
                                radius="full",
                                height="50px",
                                border="1px solid rgba(255,255,255,0.08)",
                                background_color="#1f2937",
                                color="#F9FAFB",
                                placeholder_color="#9CA3AF",
                            ),
                            rx.button(
                                rx.icon(tag="send", size=18),
                                type="submit",
                                size="3",
                                radius="full",
                                background="linear-gradient(90deg, #5dd9c1, #b58c4a)",
                                color="white",
                                padding="16px",
                                box_shadow="0 6px 18px rgba(93, 217, 193, 0.24)",
                                _hover={"background": "linear-gradient(90deg, #c7a45a, #b58c4a)", "transform": "scale(1.03)"},
                                transition="all 0.2s",
                                disabled=ChatState.is_loading
                            ),
                            width="100%",
                            spacing="3",
                            align="center"
                        ),
                        width="100%",
                        padding_top="20px",
                        border_top="1px solid rgba(255, 255, 255, 0.08)",
                    ),
                    on_submit=ChatState.handle_submit,
                    reset_on_submit=True,
                    width="100%"
                ),

                width="100%",
                max_width="900px",
                margin="0 auto",
                background="linear-gradient(180deg, rgba(17,24,39,0.96), rgba(31,41,55,0.98))",
                border_radius="32px",
                border="1px solid rgba(255,255,255,0.08)",
                box_shadow="0 26px 80px -28px rgba(0, 0, 0, 0.45)",
                padding="30px",
                height="85vh",
                overflow="hidden"
            ),
            width="100%",
            background="linear-gradient(180deg, #111827 0%, #1F2937 100%)",
            padding="40px 20px",
            min_height="100vh",
            on_mount=ChatState.on_mount
        )
    )

def message_pair(item):
    return rx.vstack(
        # User Message
        rx.hstack(
            rx.spacer(),
            rx.box(
                rx.text(item["question"], color="#F9FAFB", font_size="15px"),
                background="#273449",
                padding="14px 20px",
                border_radius="20px 20px 0px 20px",
                box_shadow="0 4px 18px rgba(0, 0, 0, 0.28)",
                max_width="75%"
            ),
            width="100%"
        ),
        
        # AI Message
        rx.hstack(
            rx.box(
                rx.icon(tag="bot", size=24, color="#d8c095"),
                padding="10px",
                background="#2C3A4F",
                border_radius="full",
                margin_right="10px"
            ),
            rx.vstack(
                rx.box(
                    rx.text(item["answer"], white_space="pre-wrap", color="#D1D5DB", font_size="15px", line_height="1.6"),
                    background="#1F2937",
                    padding="16px 20px",
                    border_radius="0px 20px 20px 20px",
                    box_shadow="0 4px 15px rgba(0,0,0,0.18)",
                    border="1px solid rgba(255,255,255,0.08)"
                ),
                rx.cond(
                    item["sources"] != "",
                    rx.hstack(
                        rx.icon(tag="info", size=12, color="#9CA3AF"),
                        rx.text(f"Source: {item['sources']}", font_size="12px", color="#9CA3AF"),
                        align="center",
                        spacing="1",
                        margin_top="4px",
                        padding_left="10px"
                    )
                ),
                align="start",
                max_width="85%"
            ),
            width="100%",
            margin_top="15px"
        ),
        width="100%",
        spacing="4"
    )