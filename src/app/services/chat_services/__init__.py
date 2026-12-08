from .chat_manager import ChatManager
from flask import current_app
from app.types import ChatManagerProtocol

chat_manager: ChatManagerProtocol = ChatManager()
current_app.extensions["ai_interface"] = chat_manager