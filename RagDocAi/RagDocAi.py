# """Welcome to Reflex! This file outlines the steps to create a basic app."""

# import reflex as rx

# from rxconfig import config


# class State(rx.State):
#     """The app state."""


# def index() -> rx.Component:
#     # Welcome Page (Index)
#     return rx.container(
#         rx.color_mode.button(position="top-right"),
#         rx.vstack(
#             rx.heading("Welcome to Reflex!", size="9"),
#             rx.text(
#                 "Get started by editing ",
#                 rx.code(f"{config.app_name}/{config.app_name}.py"),
#                 size="5",
#             ),
#             rx.link(
#                 rx.button("Check out our docs!"),
#                 href="https://reflex.dev/docs/getting-started/introduction/",
#                 is_external=True,
#             ),
#             spacing="5",
#             justify="center",
#             min_height="85vh",
#         ),
#     )


# app = rx.App()
# app.add_page(index)

# import reflex as rx
# from RAG_PROJECT.components.navbar import navbar
# from RAG_PROJECT.components.footer import footer
# from RAG_PROJECT.components.hero import hero
# def home():
#     return rx.box(
#         navbar(),
#         hero(),
#         footer(),
#         bg="white",
#         min_height="100vh",
#     )


# def upload_documents():
#     return rx.text("Upload your documnets here!")

# def History():
#     return rx.text("History of Perivous chats")

# def about():
#     return rx.text("about the app.....")

# app=rx.App()
# app.add_page(home,route ='/')
# app.add_page(upload_documents, route='/upload_documents')
# app.add_page(History, route= '/history')
# app.add_page(about,route='/about')

import reflex as rx

from RagDocAi.pages.about import about
from RagDocAi.pages.home import home
from RagDocAi.pages.upload import upload
from RagDocAi.pages.chat import chat
from RagDocAi.pages.history import history

app = rx.App(
    theme=rx.theme(
        appearance="light",
        has_background=True,
    )
)

app.add_page(
    home,
    route="/",
    title="RagDocAI – Talk to Your Documents with AI",
)
app.add_page(
    upload,
    route="/upload",
    title="Upload | RagDocAI – Talk to Your Documents with AI",
)
app.add_page(
    chat,
    route="/chat",
    title="Chat | RagDocAI – Talk to Your Documents with AI",
)
app.add_page(
    history,
    route="/history",
    title="History | RagDocAI – Talk to Your Documents with AI",
)
app.add_page(
    about,
    route="/about",
    title="About | RagDocAI – Talk to Your Documents with AI",
)



