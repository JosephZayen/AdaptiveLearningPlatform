from app.types import AIInterfaceProtocol
from .ai_interface import AIInterface
from flask import current_app

ai_interface_instance: AIInterfaceProtocol = AIInterface()
current_app.extensions["ai_interface"] = ai_interface_instance