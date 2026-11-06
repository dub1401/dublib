from types import MappingProxyType
from typing import Literal

from rich.markup import escape

from dublib.cli.text_styler import TextStyler

from .types import MessageType

__COLORS: MappingProxyType[MessageType | None, str | None] = MappingProxyType({
	MessageType.Debug: "white",
	MessageType.Info: None,
	MessageType.Error: "red",
	MessageType.Warning: "yellow",
	MessageType.Critical: "red",
	None: None,
})

def generate_message(text: str, message_type: MessageType | None = None, origin: str | None = None, colorize: Literal["ansi", "rich"] | None = "ansi") -> str:
	"""
	Generate styled message.

	:param text: Message text.
	:type text: str
	:param message_type: Message type.
	:type message_type: MessageType | None
	:param origin: Message origin.
	:type origin: str | None
	:return: Styled message in format: `[{ORIGIN}:{TYPE}] {MESSAGE}`.
	:rtype: str.

	Args:
		text (str): Message text.
		message_type (MessageType | None): Message type.
		origin (str | None): Message origin.
		colorize (Literal["ansi", "rich"] | None): Convert into ANSI-styled text or Rich format if not `None`.

	Returns:
		str: Description.
	"""

	origin_part: str = origin or ""
	type_part: str = message_type.name.lower() if message_type else ""
	separator: str = ":" if origin_part and type_part else ""

	message: str = f"{type_part}{separator}{origin_part}"

	if message:
		if message_type or origin: message = escape(f"[{message}]")
		text = f" {text}"

	message += text

	if not colorize:
		return message

	color: str | None = __COLORS[message_type]

	if not color:
		return message

	rich_message: str = f"[{color}]{message}[/{color}]"

	if colorize == "ansi":
		return TextStyler().convert(rich_message)

	return rich_message
